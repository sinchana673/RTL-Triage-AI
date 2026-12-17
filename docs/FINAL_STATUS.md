# Release evidence and remaining checks (17 December 2026)

- Adaption Adaptive Data: Success, 1,728 processed rows.
- Adaption AutoScientist: Success; Qwen3.5 4B, SFT LoRA, 3 epochs, rank 32, alpha 64; run identifier `adaption_qwen3_5_4b_train_csv_e0f1b223`.
- Adaption dashboard text: `Gain: 52.5%`. Meaning of gain, evaluation set, and accuracy improvement have **not** been independently validated.
- Hugging Face: https://huggingface.co/sinchanar673/RTL-Triage-AI-Qwen3.5-4B . Screenshot shows 11 adapter/tokenizer/model-card files committed, including `adapter_model.safetensors`.
- Kaggle: screenshot shows `adaption_train_csv` model and an `RTL-Triage AI` model page under Kaggle handle `sinchana56743`. Do not claim either contains weights until its model variation files are verified. Paste the exact public URL into the submission form.
- Independent held-out test: 270 synthetic examples in `data/test.jsonl`; **no verified before/after scores yet**. Do not use this file for training.
- Original dataset: 1,620 *synthetic* examples. Example data are not real compiler outputs.
- Base model export pointer: `togethercomputer/Qwen3.5-4B`; base-model download and compatibility remain unverified.

## Final actions

1. Verify Kaggle model variation includes actual adapter weights; copy verified public link.
2. Create public GitHub repository and upload these code, data, and documentation files, **not the 190MB weight archive**.
3. Publish LinkedIn post using only supported facts and the real Hugging Face/Kaggle URLs.
4. Submit HackCulture form by December 17; user-provided guidelines say submission cannot be edited.
5. When possible, evaluate tuned and untuned same base model on held-out and independent real compiler logs.
