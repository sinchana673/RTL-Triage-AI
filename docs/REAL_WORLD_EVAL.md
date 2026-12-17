# Independent evaluation for credible results

Synthetic train/test sets may share the same assumptions and can inflate generalization claims. For a competitive submission, produce a second dataset of *real observed compiler errors* from publicly available, license-compatible sources, or from logs you own and are allowed to release.

## Practical validation protocol

1. Select 30–100 independent public SystemVerilog / Verilator / Icarus / slang log examples, with source repository, commit/release, compiler version, license, and link. Avoid secret chip/SoC logs or customer data.
2. For each, annotate: the **first actionable diagnostic**; one of the supported blocker classes, or insufficient_log; the next safe investigative action. Note when the excerpt lacks enough context for a definite root cause.
3. Preserve complete original log text in the source repository when its license permits, but avoid personal information and machine paths. Otherwise store link and minimal quote with proper attribution.
4. Have at least one human RTL engineer inspect labels. Prefer a second independent reviewer on ambiguous items.
5. Never use those cases during Adaption Adaptive Data, dataset generation, training, hyperparameter decisions, or prompt engineering. If you tune on a validation set, create a fresh final test.
6. Query **base model and adapted model with identical prompts and generation settings**. Save raw output JSONL, executable commands, environment/version information, and full error-analysis CSV.
7. Report class accuracy, class macro-F1, next-action accuracy, evidence copy, abstention behavior and joint correctness. Include a simple log-regex baseline to contextualize a model's value.
8. Make claims proportional to measured evidence. Results on small, synthetic, or selected tests are not state of the art.

Example independent record shape (make sure these are actual annotations):

```json
{
  "id": "R0001",
  "source_url": "REPLACE_WITH_LICENSED_REAL_SOURCE",
  "compiler_version": "REPLACE_WITH_REAL_VERSION",
  "prompt": "REPLACE_WITH_ORIGINAL_EVALUATION_PROMPT",
  "expected": {
    "blocker_class": "REPLACE_WITH_HUMAN_LABEL",
    "evidence": "REPLACE_WITH_VERBATIM_LOG_LINE",
    "root_cause": "REPLACE_WITH_CAUTIONED_DESCRIPTION",
    "next_action_code": "REPLACE_WITH_HUMAN_LABEL",
    "next_safe_step": "REPLACE_WITH_FIRST_CHECK",
    "needs_more_context": false
  }
}
```

Note: The evaluator expects `id`, `prompt`, and `expected`; extra provenance fields are ignored. You can run it against a separate `real_test.jsonl`.
