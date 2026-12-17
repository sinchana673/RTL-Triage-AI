#!/usr/bin/env python3
"""Generate an honest Markdown comparison from *actual* base and adapted predictions."""
import argparse
import json
from pathlib import Path
from evaluate import evaluate, load_jsonl

METRICS = [
    ("Class accuracy", "class_accuracy_pct"),
    ("Class macro-F1", "class_macro_f1_pct"),
    ("Next-action accuracy", "next_action_accuracy_pct"),
    ("Evidence line copied", "evidence_copy_pct"),
    ("Abstention flag accuracy", "abstention_flag_accuracy_pct"),
    ("JSON schema complete", "schema_complete_pct"),
    ("Joint correctness", "joint_correct_pct"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", default="data/test.jsonl")
    parser.add_argument("--base", required=True)
    parser.add_argument("--adapted", required=True)
    parser.add_argument("--out", default="MODEL_COMPARISON.md")
    args = parser.parse_args()
    base, base_rows = evaluate(args.test, args.base)
    adapted, adapted_rows = evaluate(args.test, args.adapted)
    if base["predictions_found"] != base["count"] or adapted["predictions_found"] != adapted["count"]:
        raise ValueError("Missing prediction rows. Complete both inference runs before generating a public comparison.")
    out = ["# RTL-Triage AI: Baseline vs Adaption-trained checkpoint", "",
           "**Dataset:** synthetic template-held-out diagnostics. No real-world/SOTA claim.",
           f"**Number of held-out examples:** {base['count']}", "",
           "| Metric | Untuned base | Fine-tuned | Absolute delta (pp) |", "|---|---:|---:|---:|"]
    for label, key in METRICS:
        delta = adapted[key] - base[key]
        out.append(f"| {label} | {base[key]:.2f}% | {adapted[key]:.2f}% | {delta:+.2f} pp |")
    out.extend(["", "## Examples where adaptation improved joint correctness", "",
                "These are actual raw model outputs evaluated by the included script, not manually rewritten examples.", ""])
    examples = {r['id']: r for r in load_jsonl(args.test)}
    hits = 0
    for b, a in zip(base_rows, adapted_rows):
        if b["id"] != a["id"]:
            raise AssertionError("Holdout ID order changed")
        if not b["joint_correct"] and a["joint_correct"]:
            ex = examples[b["id"]]
            log = ex['prompt'].split('LOG:\n',1)[-1]
            # Render model outputs as indented plain text, safe even if model returns markdown fences.
            out.extend([f"### {a['id']}", "", "Input log:", "",
                        *[f"    {x}" for x in log.splitlines()], "", "Base output:", "",
                        *[f"    {x}" for x in b['raw_output'].splitlines()], "",
                        "Fine-tuned output:", "",
                        *[f"    {x}" for x in a['raw_output'].splitlines()], ""])
            hits += 1
            if hits >= 5:
                break
    if hits == 0:
        out.append("No examples of joint-correctness improvement were found; do not claim a gain.\n")
    out.extend(["## Limitations", "", "This evaluation is generated from synthetic logs and template-held-out test messages,",
                "which are related to the training generator. Independent, genuine compiler-log tests",
                "and a transparent rules-based baseline are needed before making broad reliability or SOTA claims.", ""])
    Path(args.out).write_text("\n".join(out),encoding="utf-8")
    print("Created", args.out)


if __name__ == "__main__":
    main()
