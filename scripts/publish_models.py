#!/usr/bin/env python3
"""Opt-in public upload of actual trained weights to HF and/or Kaggle.

No upload occurs without --publish. Does not infer licenses, repo names,
or credential state. Inspect the checkpoint, card, and rights first.
"""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights-dir", type=Path, required=True, help="Extracted, verified weights and configs")
    parser.add_argument("--hf-repo", help="username/rtl-triage-ai")
    parser.add_argument("--kaggle-handle", help="username/rtl-triage-ai/pyTorch/lora-adapter")
    parser.add_argument("--kaggle-license", help="Actual verified Kaggle license identifier")
    parser.add_argument("--publish", action="store_true", help="Explicitly upload to the public internet")
    args = parser.parse_args()
    if not args.hf_repo and not args.kaggle_handle:
        parser.error("Provide at least one --hf-repo or --kaggle-handle")
    if not args.weights_dir.is_dir():
        parser.error(f"Not a directory: {args.weights_dir}")
    files = sorted(p.relative_to(args.weights_dir).as_posix() for p in args.weights_dir.rglob("*") if p.is_file())
    print("Files selected for publication:", *files, sep="\n  ")
    print("Hugging Face repo:", args.hf_repo or "SKIP")
    print("Kaggle model handle:", args.kaggle_handle or "SKIP")
    if not args.publish:
        print("DRY RUN. No public upload made. Re-run with --publish after reviewing licensing and secrets.")
        return
    if not any(name.endswith(".safetensors") for name in files):
        parser.error("No .safetensors weights found. Refusing to publish an empty/untrained model.")
    if args.hf_repo:
        from huggingface_hub import HfApi
        client = HfApi()
        client.create_repo(repo_id=args.hf_repo, repo_type="model", exist_ok=True)
        client.upload_folder(folder_path=str(args.weights_dir), repo_id=args.hf_repo,
                             repo_type="model", commit_message="Publish verified RTL-Triage checkpoint")
        print("Hugging Face upload requested for:", args.hf_repo)
    if args.kaggle_handle:
        if not args.kaggle_license:
            parser.error("Kaggle upload requires --kaggle-license. Confirm the base model redistribution terms.")
        import kagglehub
        kagglehub.model_upload(args.kaggle_handle, str(args.weights_dir), license_name=args.kaggle_license)
        print("Kaggle upload requested for:", args.kaggle_handle)


if __name__ == "__main__":
    main()
