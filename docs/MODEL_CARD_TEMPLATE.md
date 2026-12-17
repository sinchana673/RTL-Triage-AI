---
language:
- en
license: other
license_name: REVIEW_BASE_MODEL_LICENSE_BEFORE_RELEASE
pipeline_tag: text-generation
tags:
- systemverilog
- rtl
- compiler-diagnostics
- adaption
- lora
---

# RTL-Triage AI (INSERT TRAINED RELEASE ID)

> **Template only:** do not publish this as a trained model card until actual weights have been uploaded and verified.

## Summary
Domain-adapted small language model for evidence-grounded classification and safe triage of SystemVerilog compilation failures. **Not a code repair or formal verification system.**

## Base model and adaptation
- Base model: INSERT exact Hugging Face model + revision
- Base license: INSERT and verify redistribution obligations
- Training: Adaption AutoScientist; algorithm INSERT (e.g., LoRA)
- Dataset ID: INSERT if public/appropriate
- Adaption run ID: INSERT if appropriate for reproducibility
- Size / LoRA rank / alpha / epochs / LR: INSERT actual recipe
- Software and versions: INSERT
- Date trained: INSERT
- Training duration/credits: INSERT verified values only

## Training data
- 1,620 initial *synthetic* instruction-completion pairs in starter kit; state actual post-processing/augmentation counts.
- Generated with fixed script seed. Fictional compiler diagnostics, not execution traces.
- Additional sources: INSERT only with licenses and links.
- Human validation: INSERT count and procedure if completed.
- Explicitly exclude held-out datasets from all adaptation.

## Independent evaluation

| Metric | Base | Adapted | Absolute change (percentage points) |
|---|---:|---:|---:|
| Category accuracy | TBD | TBD | TBD |
| Category macro-F1 | TBD | TBD | TBD |
| Next action accuracy | TBD | TBD | TBD |
| Evidence-copy rate | TBD | TBD | TBD |
| Joint correctness | TBD | TBD | TBD |

Report synthetic-template benchmark and independently sourced real logs separately. Add exact command, model revisions, heldout sample sizes, decoding settings, prediction JSONL, and error analysis CSV. **Never invent a score.**

## Intended use
Initial triage of Verilog/SystemVerilog build failures by hardware engineers; prioritize the first actionable error, distinguish frontend limitations from RTL problems, and recommend a reversible next check.

## Out-of-scope use and limitations
- Not a compiler, formal proof engine, or guaranteed fix generator.
- May misclassify multi-error or truncated logs, special tools/versions, and unfamiliar constructs.
- Training data is heavily synthetic; actual compiler-log reliability needs separate evidence.
- Do not trust suggested changes on production hardware without human review.
- Must not be trained on or publish proprietary RTL/IP without authorization.

## Loading LoRA checkpoint
Document exact base revision and compatible `transformers` / `peft` versions. Adapter files typically include `adapter_config.json` and `adapter_model.safetensors`. Add a verified loading command after testing your published repo.

## Links
- GitHub: INSERT
- Kaggle model: INSERT
- Dataset/provenance: INSERT
- Benchmark results: INSERT

## License
INSERT verified actual weights license, respecting base model license and platform terms. Do not leave placeholder front matter on release.
