#!/usr/bin/env python3
"""Generate labeled, *synthetic* SystemVerilog build-log triage data.

All logs are invented examples, not actual compilations.  The evaluation set
uses different surface templates; an independent real-world test is still needed.
"""
import argparse
import csv
import json
import random
from pathlib import Path

CLASSES = {
    "missing_module": {
        "action": "check_manifest",
        "cause": "The referenced module definition is unavailable to this build, or its name does not match the instance.",
        "step": "Check the source manifest and search for the exact module declaration before editing RTL.",
        "train": [
            "{f}:{n}: error: Unknown module type: {unit}",
            "ERROR at {f}:{n}: module '{unit}' was not found in the compilation inputs",
            "Elaboration failed ({f}:{n}): unresolved module '{unit}'",
        ],
        "eval": [
            "{f}({n}): error ELAB-201: Cannot bind instance to module '{unit}'",
            "[elaborate] '{unit}' has no visible definition (referenced at {f}, line {n})",
        ],
    },
    "syntax_error": {
        "action": "inspect_syntax_context",
        "cause": "A syntax or block-delimiter mismatch exists at or before the reported token; the exact edit cannot be inferred from this log alone.",
        "step": "Inspect the reported line and nearby begin/end or declaration delimiters; make the smallest confirmed fix.",
        "train": [
            "{f}:{n}: syntax error, unexpected token 'end'",
            "Parser error in {f}:{n}: unexpected 'endmodule'",
            "ERROR {f}:{n}: unexpected token ';' while parsing a statement",
        ],
        "eval": [
            "{f}({n}): parse failed: token 'end' not expected here",
            "[syntax] mismatched block terminator near {f} line {n}",
        ],
    },
    "include_not_found": {
        "action": "check_include_path",
        "cause": "An include directive refers to a file that the build cannot resolve using its configured include search paths.",
        "step": "Verify the include filename, -I search paths, and whether the header exists in the checked-out sources.",
        "train": [
            "{f}:{n}: fatal: cannot open include file '{header}'",
            "ERROR {f}:{n}: `include \"{header}\" - file not found",
            "Preprocessor failed at {f}:{n}: missing header {header}",
        ],
        "eval": [
            "{f}({n}): PP102: unable to resolve `include '{header}'",
            "[preprocess] header '{header}' not in search path (requested by {f}:{n})",
        ],
    },
    "package_not_found": {
        "action": "check_package_order",
        "cause": "The imported package was not available to the compiler when this unit was processed.",
        "step": "Check the package declaration and compile order; confirm its source file is included in the manifest.",
        "train": [
            "{f}:{n}: error: Package '{pkg}' not found during import",
            "ERROR {f}:{n}: unknown package '{pkg}'",
            "Import resolution failure: {pkg}::* not declared at {f}:{n}",
        ],
        "eval": [
            "{f}({n}): PKG404: cannot resolve import of {pkg}::*",
            "[elaboration] package symbol table lacks '{pkg}' ({f}:{n})",
        ],
    },
    "parameter_width": {
        "action": "inspect_parameter_math",
        "cause": "A parameter expression produces a non-positive or otherwise invalid declared width for this configuration.",
        "step": "Evaluate the parameters and width expression for the selected configuration; add a validated minimum-width guard if needed.",
        "train": [
            "{f}:{n}: error: computed packed width {neg} is invalid (WIDTH={small})",
            "Elaboration error at {f}:{n}: width expression WIDTH-3 resolved to {neg}",
            "ERROR {f}:{n}: non-positive bit width {neg} from parameter expression",
        ],
        "eval": [
            "{f}({n}): SIZE-7: field width evaluated to {neg}; a positive size is required",
            "[parameterize] invalid packed-vector dimension (computed width={neg}) in {f}:{n}",
        ],
    },
    "multiple_drivers": {
        "action": "inspect_driver_sources",
        "cause": "More than one source is driving the same signal in the compiled design.",
        "step": "Locate all assignments and drivers of the named signal and determine whether the topology is intentional.",
        "train": [
            "{f}:{n}: error: multiple drivers detected on signal '{sig}'",
            "ERROR {f}:{n}: net '{sig}' has conflicting drivers",
            "Lint error at {f}:{n}: multiply-driven variable {sig}",
        ],
        "eval": [
            "{f}({n}): DRV201: more than one active driver for '{sig}'",
            "[elaborate] conflicting continuous/procedural assignments to {sig} ({f}:{n})",
        ],
    },
    "width_mismatch": {
        "action": "check_port_widths",
        "cause": "A connection width differs from the formal port width; whether extension or truncation is intended needs checking.",
        "step": "Compare the declaration and actual connection widths and verify any intended truncation or extension.",
        "train": [
            "{f}:{n}: warning-as-error: port '{port}' expects {expected} bits, got {actual}",
            "ERROR {f}:{n}: connection width mismatch for {port}: formal {expected}, actual {actual}",
            "Width checking failed at {f}:{n}: {port} connected with {actual} bits; requires {expected}",
        ],
        "eval": [
            "{f}({n}): PORTSIZE: terminal '{port}' is {expected}-bit but expression is {actual}-bit",
            "[elaborate] incompatible widths on '{port}' ({actual} -> {expected}) at {f}:{n}",
        ],
    },
    "unsupported_construct": {
        "action": "check_tool_support",
        "cause": "The selected parser or frontend reports that it cannot handle a language construct; this does not prove the RTL is invalid.",
        "step": "Check frontend/version language support; isolate a parser-only workaround without changing production RTL.",
        "train": [
            "{f}:{n}: error: unsupported SystemVerilog construct '{feature}'",
            "Frontend at {f}:{n}: not implemented: {feature}",
            "ERROR {f}:{n}: parser does not support '{feature}'",
        ],
        "eval": [
            "{f}({n}): UNSUP-19: this frontend cannot lower '{feature}'",
            "[parser capability] unsupported feature {feature} encountered in {f} line {n}",
        ],
    },
    "insufficient_log": {
        "action": "collect_first_error",
        "cause": "The supplied log contains only a summary or exit code; it does not identify the underlying compilation blocker.",
        "step": "Capture the full compiler output and locate the first substantive error before proposing a code change.",
        "train": [
            "Build failed with exit code 1; diagnostic output was truncated",
            "compile: failed; see earlier messages (not included)",
            "Pipeline result: FAILURE; error details were omitted by log filter",
        ],
        "eval": [
            "[CI summary] compile job exited nonzero; stderr artifact unavailable",
            "RTL build status: FAILED; compiler diagnostics not retained",
        ],
    },
}

REPO_DIR = Path(__file__).resolve().parents[1]
NAMES = ["mux", "fifo", "arb", "dma", "regfile", "spi", "uart", "async", "frame", "cache", "ctrl", "bridge", "stream", "packet", "timer", "vector", "bus", "sync"]
FEATURES = ["clocking block", "interface modport", "nested streaming operator", "checker construct", "tagged union", "assertion sequence", "let declaration"]
WARNINGS = [
    "note: compiler front-end initialized",
    "warning: parameter override was ignored in an unrelated unit",
    "info: 23 design units scanned",
    "warning: unused signal identified in monitor module",
    "info: running preprocessor and elaboration passes",
    "note: incremental cache will be rebuilt",
    "warning: lint checks enabled",
]

HEADER = ("Diagnose the first actionable SystemVerilog compilation blocker using only the log. "
          "Return one JSON object with keys blocker_class, evidence, root_cause, "
          "next_action_code, next_safe_step, needs_more_context. "
          "Do not invent a patch or claim a module exists. If only a build summary "
          "is shown, ask for the first substantive compiler error.\n\nLOG:\n")


def case_for(kind, rng, split):
    vocab = {
        "f": f"rtl/{rng.choice(NAMES)}_{rng.choice(NAMES)}.sv",
        "n": rng.randint(8, 415),
        "unit": f"{rng.choice(NAMES)}_{rng.choice(['core', 'top', 'engine', 'wrapper'])}",
        "pkg": f"{rng.choice(NAMES)}_{rng.choice(['cfg_pkg', 'types_pkg', 'defs'])}",
        "header": f"{rng.choice(NAMES)}_{rng.choice(['defs', 'cfg', 'macros'])}.svh",
        "sig": f"{rng.choice(NAMES)}_{rng.choice(['valid', 'ready', 'data', 'req'])}",
        "port": f"{rng.choice(NAMES)}_{rng.choice(['i', 'o', 'valid_i', 'data_o'])}",
        "feature": rng.choice(FEATURES),
        "expected": rng.choice([16, 32, 64, 128]),
        "small": 1,
        "neg": -2,
    }
    vocab["actual"] = rng.choice([x for x in [8, 16, 24, 32, 48, 64, 128] if x != vocab["expected"]])
    spec = CLASSES[kind]
    templates = spec["train"] if split == "train" else spec["eval"]
    line = rng.choice(templates).format(**vocab)
    if kind == "insufficient_log":
        items = [rng.choice(["Starting build", "compilation stage entered", "CI runner active"]), line]
    else:
        # Warning distractors are not the blocker. Explicitly place the gold
        # diagnostic as the first real error; following lines are summaries.
        items = [rng.choice(WARNINGS), rng.choice(WARNINGS), line]
        if rng.random() < 0.75:
            items.append(rng.choice(["compilation terminated", "build failed: nonzero exit status", "ERROR: 1 fatal diagnostic", "make: *** [rtl] Error 2"]))
    if rng.random() < 0.5:
        items.insert(0, f"$ compile -sv -top {rng.choice(NAMES)}_top")
    # Include a realistic, independent CI run identifier to prevent exact duplicate prompts.
    items.insert(0, f"[build-job {rng.getrandbits(48):012x}]")
    prompt = HEADER + "\n".join(items)
    completion = {
        "blocker_class": kind,
        "evidence": line,
        "root_cause": spec["cause"],
        "next_action_code": spec["action"],
        "next_safe_step": spec["step"],
        "needs_more_context": kind == "insufficient_log",
    }
    return {"prompt": prompt, "completion": completion}


def build(out, train_per_class, test_per_class, seed):
    out.mkdir(parents=True, exist_ok=True)
    train_rng = random.Random(seed)
    test_rng = random.Random(seed + 9001)
    training, test = [], []
    for kind in CLASSES:
        for _ in range(train_per_class):
            training.append(case_for(kind, train_rng, "train"))
        for _ in range(test_per_class):
            test.append(case_for(kind, test_rng, "eval"))
    train_rng.shuffle(training)
    test_rng.shuffle(test)
    with (out / "train.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["prompt", "completion"])
        writer.writeheader()
        for entry in training:
            writer.writerow({"prompt": entry["prompt"], "completion": json.dumps(entry["completion"], ensure_ascii=False)})
    with (out / "test.jsonl").open("w", encoding="utf-8") as handle:
        for i, entry in enumerate(test):
            handle.write(json.dumps({"id": f"T{i:04d}", "prompt": entry["prompt"], "expected": entry["completion"]}, ensure_ascii=False) + "\n")
    manifest = {
        "synthetic_only": True,
        "seed": seed,
        "class_names": sorted(CLASSES),
        "train_rows": len(training),
        "holdout_rows": len(test),
        "generation_note": "Template-generated synthetic logs; do not treat as real-world compiler logs or SOTA benchmark.",
        "split_note": "Held-out test uses different diagnostic surface templates; neither file has been processed by Adaption.",
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {len(training)} synthetic train and {len(test)} template-held-out test examples to {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=REPO_DIR / "data")
    ap.add_argument("--train-per-class", type=int, default=180)
    ap.add_argument("--test-per-class", type=int, default=30)
    ap.add_argument("--seed", type=int, default=20261217)
    args = ap.parse_args()
    if args.train_per_class < 112:
        ap.error("Set at least 112 training rows per class to meet Adaption's 1,000-row SFT minimum")
    build(args.out, args.train_per_class, args.test_per_class, args.seed)
