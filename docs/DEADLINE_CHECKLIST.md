# Same-day submission execution order

The user's official challenge is HackCulture's **Adaptive Intelligence Challenge**, not the separate Hackyard/Unstop Adaption Dataset Challenge. The HackCulture page says final submission closes **17 December 2026**; confirm the exact timezone/hour on the logged-in submission page.

## Highest-priority path

- [ ] Register or confirm registration on HackCulture; open final submission and note exact required fields.
- [ ] Sign in to Adaption; claim available credits, connect Hugging Face and Kaggle only when required, and create an API key securely if using the SDK.
- [ ] Upload **only `data/train.csv`** via Adaptive Data. Do **not** upload `data/test.jsonl` to training or expansion.
- [ ] Apply Blueprint and any beneficial adaptation recipes. Check the exact evidence line is preserved in 10 randomly sampled rows.
- [ ] Record original/adapted dataset quality, and take screenshots of recipe and result.
- [ ] Launch **one modest SFT AutoScientist LoRA job immediately after checking credits**. Do not burn all credits augmenting to 20,000 rows before you have a trained checkpoint.
- [ ] While the job runs, publish GitHub repo with generator/evaluator/test/docs (no secrets); write a short demo/README.
- [ ] Run baseline model on held-out test using `scripts/predict_hf.py` or a verified equivalent inference method.
- [ ] When training finishes, download checkpoint and verify it includes actual adapter/full weight files; save run ID, recipe and training win rate.
- [ ] Run fine-tuned inference on same held-out test; compare score files and inspect failures. **Record real numbers only.**
- [ ] Complete model card with actual base model license and training details.
- [ ] Upload trained model weights to Hugging Face and Kaggle Model Hub; open both model URLs in a private browser window to confirm public accessibility.
- [ ] Publish LinkedIn post only with true claims and real links; copy public post URL.
- [ ] Fill HackCulture form with GitHub, LinkedIn, Hugging Face and Kaggle links; save/submit only after checking every field. Re-open confirmation to verify status.

## Extra improvements, only if the above is secure

- [ ] Build a second small real compiler-log test and run same evaluation.
- [ ] Add error-analysis examples showing base failed and adapted succeeded (with raw evidence).
- [ ] Add one side-by-side demo video/GIF: log -> base -> adapted -> evidence highlight.
- [ ] Include an ultra-simple rules-based baseline to contextualize the learned model.
- [ ] Link Adaption Visualize screenshots showing data quality or class coverage with row-level evidence.

## If something fails

- Adaption model job queued: do not falsely claim success. Keep a public repo and dataset, but prioritize the release requirement when training completes.
- SFT says insufficient rows: verify post-adaptation row count is ≥1,000; re-add or augment training examples only.
- No Hugging Face model weights: a repo with just a model card does not satisfy open-weight release.
- Kaggle model page not live: upload model files, not just dataset and notebook, unless organizers explicitly confirm another format.
- Baseline comparison not run: state "not evaluated" rather than inventing accuracy percentages.
