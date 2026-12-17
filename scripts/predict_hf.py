#!/usr/bin/env python3
"""Optional local/Colab inference for a base model or an Adaption LoRA adapter.

Run this with a GPU. Uses the same prompt/generation setup for base and fine-tune.
For LoRA archives, extract the checkpoint and pass --adapter-dir.
"""
import argparse
import json
from pathlib import Path


def load_jsonl(path):
    with Path(path).open(encoding="utf-8") as fp:
        return [json.loads(line) for line in fp if line.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base-model", default="Qwen/Qwen3.5-4B")
    ap.add_argument("--adapter-dir", help="Path to extracted adapter_config.json and adapter weights")
    ap.add_argument("--test", default="data/test.jsonl")
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--max-new-tokens", type=int, default=220)
    args = ap.parse_args()
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(args.base_model)
    model = AutoModelForCausalLM.from_pretrained(args.base_model, torch_dtype="auto", device_map="auto")
    if args.adapter_dir:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter_dir)
    model.eval()
    rows = load_jsonl(args.test)
    if args.limit:
        rows = rows[:args.limit]
    with Path(args.out).open("w", encoding="utf-8") as fp:
        for i, row in enumerate(rows):
            prompt = row["prompt"]
            if tokenizer.chat_template:
                rendered = tokenizer.apply_chat_template(
                    [{"role": "user", "content": prompt}],
                    tokenize=False, add_generation_prompt=True,
                )
            else:
                rendered = prompt
            inputs = tokenizer(rendered, return_tensors="pt").to(model.device)
            with torch.inference_mode():
                output = model.generate(**inputs, max_new_tokens=args.max_new_tokens,
                                        do_sample=False, pad_token_id=tokenizer.eos_token_id)
            text = tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
            fp.write(json.dumps({"id": row["id"], "output": text}, ensure_ascii=False) + "\n")
            if (i + 1) % 25 == 0:
                print(f"{i+1}/{len(rows)}")
    print(f"Wrote {len(rows)} unedited model predictions to {args.out}")


if __name__ == "__main__":
    main()
