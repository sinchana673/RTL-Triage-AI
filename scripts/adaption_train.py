#!/usr/bin/env python3
"""Launch AutoScientist on an existing Adapted Data dataset ID.

This spends account credits only when --launch is supplied. Run after checking
Adaption's quoted credit estimate in the app. Use the app if you prefer.
"""
import argparse


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dataset-id", required=True, help="Existing finished Adaptive Data dataset ID")
    ap.add_argument("--model", default="Qwen/Qwen3.5-0.8B")
    ap.add_argument("--launch", action="store_true", help="Explicitly authorize a credit-consuming training job")
    args = ap.parse_args()
    print(f"Dataset: {args.dataset_id}\nBase: {args.model}")
    if not args.launch:
        print("DRY RUN ONLY. Check credit cost in Adaption UI; rerun with --launch to create the job.")
        return
    from adaption import Adaption
    client = Adaption()
    run = client.autoscientist.create(dataset_id=args.dataset_id, model=args.model)
    print(f"AutoScientist run ID: {run.id}\nStatus: {run.status}")
    print("Record this run ID. Monitor job progress in the Adaption dashboard.")


if __name__ == "__main__":
    main()
