# LinkedIn post - copy only after checking public URLs

I built and trained **RTL-Triage AI** for the Adaption x HackCulture Adaptive Intelligence Challenge.

RTL build failures can produce many cascading compiler messages. My project trains a domain-specialized Qwen3.5 4B LoRA adapter to identify the first actionable Verilog/SystemVerilog build blocker, quote evidence from the log, and suggest the next safe debugging check.

The workflow includes 1,620 synthetic instruction examples across nine categories, expanded to 1,728 rows in Adaption Adaptive Data. AutoScientist completed supervised fine-tuning successfully and reported a **52.5% gain on its internal measure**. I am treating that as a platform-reported metric, *not* a verified accuracy improvement; independent before/after and real-compiler evaluations remain to be completed.

Open LoRA adapter: https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B
Kaggle: [ADD VERIFIED PUBLIC KAGGLE MODEL LINK]
Code and dataset generator: [ADD VERIFIED PUBLIC GITHUB REPOSITORY LINK]

I focused on evidence-grounded debugging rather than guessing code patches, and documented where the synthetic dataset may not reflect real compiler behavior.

#AdaptiveIntelligenceChallenge #Adaption #HackCulture #AIEngineering #OpenSourceAI #SystemVerilog #LoRA
