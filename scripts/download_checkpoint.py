#!/usr/bin/env python3
"""Download the best checkpoint produced by a successful AutoScientist run."""
import argparse


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--out", default="best-checkpoint.tgz")
    args = ap.parse_args()
    from adaption import Adaption
    client = Adaption()
    run = client.autoscientist.get(args.run_id)
    print(f"Run status: {run.status} | best win rate: {run.best_win_rate}")
    if run.status != "succeeded" or not run.download_available:
        raise RuntimeError("Run is not succeeded or has no downloadable checkpoint")
    with client.autoscientist.with_streaming_response.download(run.id) as response:
        response.stream_to_file(args.out)
    print(f"Wrote {args.out}. Extract it and inspect the weights before publication.")


if __name__ == "__main__":
    main()
