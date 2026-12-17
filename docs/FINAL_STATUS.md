# Release and evaluation status (December 18, 2026)

## Completed
- Adaptive Data training rows: 1,620 original synthetic instruction examples; Adaption processed 1,728 after augmentation.
- Adaption AutoScientist: Qwen3.5-4B, SFT with LoRA (rank 32, alpha 64, three epochs); training status Success.
- Public Hugging Face adapter: https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B .
- Kaggle model attached and loaded in GPU notebook: https://www.kaggle.com/models/sinchana56743/adaption_trai-cdc77bff-0cf8-4c26-80d5-db9abdba84f0 .
- Public Kaggle demonstration and baseline comparison: https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark .
- Public GitHub with training code, generated data, evaluation harness, and five external compiler-error snippets: https://github.com/sinchana673/RTL-Triage-AI .

## Reported smoke-test measurements (participant's Kaggle output)
| Dataset | Model | Blocker-class accuracy | Joint correctness |
|---|---|---:|---:|
| Synthetic n=9 (one category representative each) | Base Qwen3.5-4B | 0% | 0% |
| Synthetic n=9 | RTL-Triage AI LoRA | 88.89% | 77.78% (7/9) |
| Public issue-reported compiler errors n=5 | Base Qwen3.5-4B | 0% | 0% |
| Public issue-reported compiler errors n=5 | RTL-Triage AI LoRA | 60% | 60% (3/5) |

Joint correctness requires schema, exact category, action code, in-log evidence, and context flag simultaneously. The reported 52.5% Adaption dashboard gain is a *separate undefined platform metric*, not independently verified accuracy improvement.

## Remaining verification and limitations
- The full 270-case synthetic benchmark is not run yet (only 9 cases sampled).
- Real error examples are short excerpts from public Verilator and Icarus Verilog issue reports; these were **reported by users**, not independently rerun on local compilers. All five expected classifications/actions are provisional.
- The untuned model's 0% scores may partly reflect strict JSON-format mismatch, not necessarily inferior general reasoning.
- The notebook and full 28 raw prediction records should be checked directly for independent auditing; no raw outputs have been invented in GitHub.
- The local Hugging Face adapter export named `togethercomputer/Qwen3.5-4B`, whereas the Kaggle-attached adapter identified `Qwen/Qwen3.5-4B` and was loaded successfully. Check artifact differences before assuming interchangeability.
- The model remains an AI *triage assistant*, not a compiler or guaranteed RTL fixer.

See [Benchmark Results](BENCHMARK_RESULTS.md) for protocol and all metrics.

## Submission
HackCulture dashboard screenshot supplied by participant displayed December 19, 2026 at 11:59 PM; confirm event timezone and exact cutoff on dashboard. LinkedIn post link remains to be supplied.
