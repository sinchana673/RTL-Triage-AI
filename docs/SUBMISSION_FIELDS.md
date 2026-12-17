# HackCulture submission - ready to paste and verify

Theme: Build, Customize & Release Your Model

Problem Statement: Build, Customize & Release Your Model

Project Title: RTL-Triage AI - Evidence-Grounded Root-Cause Diagnosis for SystemVerilog Build Failures

Briefly describe your idea:
RTL-Triage AI is a domain-specialized AI model that diagnoses Verilog/SystemVerilog compilation and elaboration failures. It learns to identify the first actionable blocker in noisy compiler logs, classify the likely cause, quote exact supporting log evidence, and recommend the smallest safe next debugging action instead of inventing patches. I created 1,620 synthetic instruction examples across nine blocker categories, then processed and expanded the training data to 1,728 rows using Adaption Adaptive Data. I fine-tuned Qwen3.5 4B using AutoScientist supervised LoRA training (3 epochs, rank 32, alpha 64). The run completed successfully and Adaption reported a 52.5% internal gain; this is not claimed as independently verified accuracy. I released the LoRA adapter weights and model documentation publicly, and built a reproducible synthetic held-out evaluation framework (270 cases) for independent base-versus-fine-tuned comparisons. Limitations include synthetic-only training data and pending compatibility/real-compiler evaluation. The goal is an openly available, evidence-grounded hardware-build triage model with measurable and reproducible diagnostic behavior.

Project GitHub repository: [ADD VERIFIED URL]
LinkedIn post link (required): [ADD PUBLISHED POST URL]
X post link: [OPTIONAL]
Kaggle link (required): [ADD VERIFIED PUBLIC MODEL URL; CHECK ADAPTER FILES]
Hugging Face link: https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B
Additional URL: [OPTIONAL]

Before pressing Save: make sure every required link opens in a signed-out browser. User-provided rules say submitted solutions cannot be changed.
