# HackCulture submission - current verified project information

**Theme / Problem Statement:** Build, Customize & Release Your Model

**Project Title:** RTL-Triage AI — Evidence-Grounded SystemVerilog Error Diagnosis

**Briefly describe your idea:**

RTL-Triage AI is a domain-specialized Qwen3.5 4B model fine-tuned with LoRA using Adaption AutoScientist to triage Verilog/SystemVerilog compilation errors. It identifies the first actionable blocker, quotes exact supporting log evidence, classifies the likely root cause, and recommends a cautious next debugging action instead of inventing patches. I generated 1,620 synthetic instruction examples across nine error categories and processed/expanded these to 1,728 training rows with Adaption Adaptive Data. Training completed successfully (LoRA rank 32, alpha 64, three epochs). A public Kaggle GPU notebook compares the untuned base model and released LoRA adapter on a 14-case exploratory smoke test: joint correctness rose from 0% to 77.78% on nine synthetic held-out examples (7/9) and from 0% to 60% on five publicly reported compiler-error excerpts (3/5). These small-sample results measure exact structured-output compliance and provisional diagnosis labels, not broad real-world accuracy; the full 270-case benchmark remains pending. Open adapter weights, reproducible data, evaluation scripts, and the Kaggle benchmark are publicly linked.

**Project GitHub repository:** https://github.com/sinchana673/RTL-Triage-AI

**LinkedIn post link (required):** [PASTE ACTUAL PUBLISHED POST URL]

**X post link:** [OPTIONAL]

**Kaggle model link (required):** https://www.kaggle.com/models/sinchana56743/adaption_trai-cdc77bff-0cf8-4c26-80d5-db9abdba84f0

**Hugging Face model link:** https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B

**Additional URL:** https://www.kaggle.com/code/sinchana56743/rtl-triage-ai-live-demo-benchmark

**Deadline:** Participant's HackCulture screenshot showed December 19, 2026, 11:59 PM (timezone unspecified). Verify in your account.

**Before submitting:** Check links from a signed-out browser, check saved notebook output files and raw predictions, and confirm the final form's edit rules.
