# RTL-Triage AI — Evidence-Grounded SystemVerilog Build Failure Diagnosis

> **Status: Open-weight model released and first base-vs-LoRA smoke test measured.** RTL-Triage AI fine-tunes **Qwen3.5-4B** to diagnose Verilog/SystemVerilog compiler errors with exact evidence and a safe next action. Training succeeded on Adaption; the participant's [public Kaggle benchmark notebook](https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark) reports improved exact structured-diagnosis scores on **9 synthetic and 5 publicly reported real-log cases**. These are small exploratory comparisons, **not** validated general-world accuracy. Adaption separately reported a **52.5% platform gain**, whose definition remains unverified.


## Released model

- **Hugging Face:** https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B (adapter weights and model card uploaded).
- **Adaption:** AutoScientist training model `adaption_qwen3_5_4b_train_csv_e0f1b223`, status Success.
- **Kaggle model:** https://www.kaggle.com/models/sinchana56743/adaption_trai-cdc77bff-0cf8-4c26-80d5-db9abdba84f0 (the adapter files were located and loaded in the user's Kaggle GPU notebook).
- **Live demo + measured benchmark:** https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark
- **Model type:** PEFT LoRA adapter; **not** a standalone 4B model.
- **Reported internal gain:** 52.5% in Adaption; precise evaluation definition not yet confirmed.

## Judge-ready results: base model vs. RTL-Triage AI

The participant's Kaggle GPU notebook generated **28 prediction records** (14 compiler-log examples × two model settings), using the same Qwen3.5-4B model with the LoRA adapter disabled/enabled, identical prompts, and deterministic decoding. The scores below are transcribed from its reported output. [See full protocol, metrics, and caveats](docs/BENCHMARK_RESULTS.md).

| Smoke-test metric | Untuned Qwen3.5-4B | Fine-tuned RTL-Triage AI | Improvement |
|---|---:|---:|---:|
| Synthetic examples (n=9): blocker class accuracy | 0.00% | **88.89%** | +88.89 pp |
| Synthetic examples (n=9): exact evidence copied | 77.78% | **88.89%** | +11.11 pp |
| Synthetic examples (n=9): joint correctness | 0.00% | **77.78%** | +77.78 pp (7/9) |
| Publicly reported compiler logs (n=5): blocker class accuracy | 0.00% | **60.00%** | +60.00 pp |
| Publicly reported compiler logs (n=5): exact evidence copied | 60.00% | **100.00%** | +40.00 pp |
| Publicly reported compiler logs (n=5): joint correctness | 0.00% | **60.00%** | +60.00 pp (3/5) |

**Watch the real model outputs:** [Kaggle live demo / benchmark notebook](https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark). **Download the scores:** [JSON](results/smoke_test_2026-12-18.json). The README's input/output example below is **a reference label**, not a model-generated sample.

**Scope warning:** This is a **14-case exploratory smoke test**, not the full 270-example benchmark. The 5 real-world error excerpts come from public compiler issue reports, but their labels are provisional and the original compilers were not run locally. The untuned base model's 0% may partly reflect failure to match the strict output schema. No state-of-the-art or broad generalization claim is made.

## Why this matters

RTL build logs mix parse errors, missing source files, elaboration problems, and tool limitations. A generic assistant may suggest speculative code changes, confuse an unsupported frontend feature with invalid RTL, or ignore the first actionable blocker. **RTL-Triage AI** is a custom model that emits a fixed, evidence-first diagnosis and the next *smallest safe step*.

**Target users:** chip/FPGA engineers, verification teams, open-source hardware contributors, and CI maintainers.

**Task:** For a Verilog/SystemVerilog build log, identify the primary blocker, quote an exact log evidence line, describe the likely root cause without overstating certainty, and recommend a safe first check. If only a summary is available, ask for the first substantive error.

## What makes it different

- **Evidence-anchored outputs:** `evidence` must exactly match a line in the supplied log.
- **Safe action taxonomy:** nine blocker categories, each with a testable next action.
- **Uncertainty handling:** recognizes insufficient logs rather than inventing a repair.
- **Reproducible baseline comparison:** same base model, prompts, decoding, and held-out examples for before/after.
- **Resource-aware adaptation:** starts with a small open base model and uses an Adaption AutoScientist LoRA recipe.

## Quick look

Input (synthetic demonstration):

```text
rtl/frame_fifo.sv:78: error: Unknown module type: packet_engine
```

Desired response (reference label, **not a real model prediction**):

```json
{
  "blocker_class": "missing_module",
  "evidence": "rtl/frame_fifo.sv:78: error: Unknown module type: packet_engine",
  "root_cause": "The referenced module definition is unavailable to this build, or its name does not match the instance.",
  "next_action_code": "check_manifest",
  "next_safe_step": "Check the source manifest and search for the exact module declaration before editing RTL.",
  "needs_more_context": false
}
```

## Project contents

| Path | Purpose |
|---|---|
| `data/train.csv` | **1,620 synthetic** supervised fine-tuning examples with `prompt` and `completion` columns |
| `data/test.jsonl` | **270 synthetic** held-out cases from different message templates, never upload for training |
| `data/manifest.json` | Dataset construction metadata and limitations |
| `data/real_issue_logs.jsonl` | Five publicly reported real compiler-error excerpts with issue links and provisional labels |
| `results/smoke_test_2026-12-18.json` | Machine-readable reported base-vs-fine-tuned 14-case scores |
| `docs/BENCHMARK_RESULTS.md` | Benchmark protocol, results, caveats, and link to real model outputs |
| `scripts/generate_data.py` | Regenerate everything deterministically (standard Python only) |
| `scripts/evaluate.py` | Category, action, evidence-copy, abstention, schema, joint success metrics |
| `scripts/predict_hf.py` | Optional same-protocol inference on base model and LoRA adapter; GPU recommended |
| `scripts/adaption_train.py` | **Opt-in** launch from an already adapted Adaption dataset ID |
| `scripts/download_checkpoint.py` | Download a successful AutoScientist checkpoint |
| `docs/BLUEPRINT.txt` | Global rules for Adaption Adaptive Data Blueprint |
| `docs/INVENT_PROMPT.txt` | Optional targeted dataset invention instructions |
| `docs/SUBMISSION_FIELDS.md` | Form-ready title and description, with honest placeholder links |
| `docs/MODEL_CARD_TEMPLATE.md` | Open-weight release documentation template |
| `docs/LINKEDIN_DRAFT.md` | Social media caption, to publish once real training is underway |
| `docs/REAL_WORLD_EVAL.md` | Independent real compiler-log evaluation protocol |
| `tests/test_dataset.py` | Structural checks on generated examples |

## Step 1 — prepare the dataset

Requirements: Python 3.10+ for data generation. No external packages needed.

```bash
python scripts/generate_data.py
python -m unittest discover -s tests -v
```

The created `train.csv` has `prompt` and `completion` columns. The outputs contain explicit JSON evidence and next action. The examples are **simulated diagnostic messages** that have not been checked by invoking a real compiler. They should not be described as observed hardware failures.

**Important:** The synthetic test templates differ from training templates, but both splits come from the same generator. Good test scores here alone would **not** establish generalization to Verilator/Icarus logs. To make a competitive benchmark, curate 30–100 genuine, licensable, independently annotated build logs with links to sources. See `docs/REAL_WORLD_EVAL.md`.

## Step 2 — build the full adaptive-data story in Adaption

1. Register for the relevant HackCulture challenge and claim credits via your own Adaption account: https://adaptionlabs.ai/app.
2. In **Adaptive Data**, upload `data/train.csv`. Map `prompt` -> prompt and `completion` -> completion.
3. Inspect the original data evaluation. Apply meaningful recipes (e.g. deduplication, hallucination mitigation). Avoid transforming the evidence lines away from the input.
4. Paste `docs/BLUEPRINT.txt` into Blueprint as a global behavior rule. Check a sample of enhanced rows before launch; the model must quote only the input log.
5. Optional: use Expand / Invent to increase domain coverage, **train split only**. Never introduce held-out test examples to any training/adaptation stage.
6. Record: dataset ID, original/adapted quality grades, row counts, credit cost, screenshots, and any changes that affected correctness.

Official source: https://docs.adaptionlabs.ai/runbooks/adaptive-data-app-walkthrough/

## Step 3 — train with AutoScientist

The Adaption documentation says **SFT requires at least 1,000 effective rows**. This package contains 1,620 training examples before processing/deduplication; verify the retained count in the dashboard. If some are removed, augment until the minimum is satisfied.

The actual Adaption job trained **Qwen3.5 4B** using SFT with LoRA (rank 32, alpha 64, three epochs, initial learning rate 5e-5) after Adaptive Data processed **1,728 rows** from 1,620 synthetic originals plus 108 additions. AutoScientist reported a **52.5% gain**; that is a platform-reported number, not an independently verified 52.5% accuracy improvement. The following CLI instructions are optional for reproducing or launching another run; do **not** relaunch unnecessarily.

Optional command-line launch **only after inspecting the cost** (this really spends credits):

```bash
pip install "adaption>=0.7.0"
export ADAPTION_API_KEY="your_private_key_here" # NEVER commit your key
python scripts/adaption_train.py --dataset-id DATASET_ID
python scripts/adaption_train.py --dataset-id DATASET_ID --launch
```

After completion:

```bash
python scripts/download_checkpoint.py --run-id RUN_ID --out best-checkpoint.tgz
mkdir -p checkpoint
# Inspect archive contents before extracting untrusted archives.
tar xf best-checkpoint.tgz -C checkpoint
```

**The Adaption training run was completed by the project participant using their authenticated account.** The training checkpoint is distributed separately as a LoRA adapter; this GitHub repository contains no 4B base model weights.

Official sources: https://docs.adaptionlabs.ai/runbooks/autoscientist-app-walkthrough/ and https://docs.adaptionlabs.ai/autoscientist/download-the-model/

## Step 4 — evaluate base versus adapted

With a sufficiently provisioned GPU / Colab environment, install compatible Torch, Transformers, Accelerate, and PEFT releases required by your selected base model. The following command pattern shows identical inference settings for both candidates:

```bash
# BASE model predictions
python scripts/predict_hf.py \
  --base-model Qwen/Qwen3.5-4B \
  --test data/test.jsonl --out data/base_predictions.jsonl

# ADAPTED model predictions: point to extracted LoRA adapter folder
python scripts/predict_hf.py \
  --base-model Qwen/Qwen3.5-4B \
  --adapter-dir checkpoint --test data/test.jsonl \
  --out data/adapted_predictions.jsonl

python scripts/evaluate.py --test data/test.jsonl \
  --predictions data/base_predictions.jsonl \
  --report data/base_metrics.json --errors data/base_errors.csv

python scripts/evaluate.py --test data/test.jsonl \
  --predictions data/adapted_predictions.jsonl \
  --report data/adapted_metrics.json --errors data/adapted_errors.csv
```

The actual weights are a **LoRA adapter**. The locally extracted Hugging Face archive's `adapter_config.json` names `togethercomputer/Qwen3.5-4B`, but the **Kaggle-attached adapter** named `Qwen/Qwen3.5-4B` and loaded successfully with `Qwen3_5ForConditionalGeneration` in the GPU notebook. The original commands above are illustrative and may require this model-specific architecture loader and verified library versions. Do not assume the two adapter exports are identical until comparing their configurations and hashes. See the working [Kaggle notebook](https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark).

**Primary metric**: joint correctness (`class`, `next_action_code`, exact in-log evidence, abstention flag, complete schema). Also report class macro-F1 and action accuracy. Report *absolute percentage-point changes*, not just percentages. The project's 14-case smoke-test results are documented separately; these scripts do not bundle the user's complete saved notebook predictions. Do not claim full 270-case results until those models have been run on all 270 examples. Scores can be low even if the training-run AutoScientist win rate is high.

## Step 5 — publish open weights and evidence

1. On Hugging Face, create a **Model** repo named `rtl-triage-ai` and upload the checkpoint's actual adapter/full weights, config, tokenizer files as applicable, and a completed model card. An adapter is acceptable as open weights *if* the base is named, licensed, available, and load instructions work.
2. On Kaggle, create a **Model** entry, publish the **same actual weight files** (or a clearly documented compatible model variation), and add reproducible evaluation links. A Kaggle dataset alone is not a substitute if the challenge expects a model release. See https://www.kaggle.com/docs/models.
3. Publish this code to GitHub; include anonymized training run metadata, metrics JSON, error analysis, source/license disclosures, demo examples and limitations.
4. Publish a LinkedIn post using `docs/LINKEDIN_DRAFT.md`, replacing only brackets backed by real links and measured results.
5. Submit **all mandatory links** on HackCulture by the currently displayed **December 19, 2026, 11:59 PM** deadline (verify the event timezone on the dashboard). Check the submission confirmation; the user's provided rules say entries cannot be modified after submission.

**Do not publish:** proprietary RTL, internal chip designs, private engineering logs, private API keys, or model weights trained on data you do not have rights to release.

## Evaluation status and next milestone

The user has completed a **small base-vs-LoRA comparison**: 9/270 synthetic held-out cases (one per class) and 5 publicly reported real compiler-error excerpts. Measured results and limitations appear above and in [docs/BENCHMARK_RESULTS.md](docs/BENCHMARK_RESULTS.md). Exact model-generated outputs are in the [Kaggle benchmark notebook](https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark), not copied into this README as invented examples.

**Not yet completed:** full 270-case benchmark, independently adjudicated real compiler-log evaluation, robust uncertainty analysis, and comparison with a format-constrained base model or deterministic parser. Small-sample improvements are promising but do not establish state-of-the-art performance.

## Technical caveats

- Synthetic diagnostics are useful for bootstrapping behavior, **not** a substitute for real data.
- Evidence copy is literal, which favors models that output exact quotations.
- A deterministic parser may solve many synthetic cases; include a rules-based baseline in a final competitive report.
- Hardware build errors often arise from earlier context omitted in short snippets; recommendations are triage, not validated fixes.
- The chosen base-model license and any generated data conditions must be checked before an unrestricted model release.
- Small or narrow fine-tunes can overfit and lose general ability. Measure the target task and at least a few unrelated prompts if credits permit.

## Licenses

The project scaffolding is MIT licensed. The synthetic example dataset is released under CC0 1.0 as a proposed dedication by the project author; external data must carry its own applicable license and attribution. Derivative model weights remain subject to the chosen base model's license and any Adaption terms.

## Optional scripted weight publication

After verifying the checkpoint files, base license, and final model card, a helper can upload to both platforms. It defaults to **dry-run**:

```bash
pip install huggingface_hub kagglehub
python scripts/publish_models.py --weights-dir checkpoint \
  --hf-repo YOUR_HF_USERNAME/rtl-triage-ai \
  --kaggle-handle YOUR_KAGGLE_USERNAME/rtl-triage-ai/pyTorch/lora-adapter \
  --kaggle-license YOUR_VERIFIED_LICENSE

# Only after you review the displayed files and have authenticated:
python scripts/publish_models.py --weights-dir checkpoint \
  --hf-repo YOUR_HF_USERNAME/rtl-triage-ai \
  --kaggle-handle YOUR_KAGGLE_USERNAME/rtl-triage-ai/pyTorch/lora-adapter \
  --kaggle-license YOUR_VERIFIED_LICENSE --publish
```

A participant uploaded the LoRA adapter to Hugging Face separately; this repository does not include the weights. Add the completed `README.md` *model card* to the checkpoint folder before publication, and inspect the resulting public model pages. One may have to configure Kaggle credentials via Kaggle's documented account workflow.

## Optional automated judge-facing results report

Once real base and adapted predictions exist, generate a comparison table and up to five **genuine** contrasting outputs:

```bash
python scripts/compare_results.py \
  --test data/test.jsonl \
  --base data/base_predictions.jsonl \
  --adapted data/adapted_predictions.jsonl \
  --out MODEL_COMPARISON.md
```

This refuses to report a comparison when either prediction file is incomplete. Add the actual run settings and model IDs above the comparison before publishing it.

## Additional real-world error-report smoke tests

See `data/real_issue_logs.jsonl` and `docs/REAL_ISSUE_LOGS.md` for five short error excerpts documented in public Verilator and Icarus Verilog GitHub issues. Each row links to its original source and has a provisional diagnosis annotation. These are **reported real tool outputs**, not locally reproduced compiler invocations; the annotations have not been independently adjudicated. The [Kaggle notebook](https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark) has since produced base and fine-tuned predictions for all five reported issues, with results detailed in [docs/BENCHMARK_RESULTS.md](docs/BENCHMARK_RESULTS.md).

After verifying a compatible base checkpoint and successfully loading the exported adapter, run both untuned and adapter models with `scripts/predict_hf.py --test data/real_issue_logs.jsonl`, then score via `scripts/evaluate.py`. The same procedure applies to the 270 synthetic held-out examples. A machine with a supported GPU is recommended.
