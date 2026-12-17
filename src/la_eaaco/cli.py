from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

from .analysis import analyze_file
from .config import load_config
from .experiment import run_study
from .plotting import plot_all


def main() -> None:
    parser = argparse.ArgumentParser(description="LA-EAACO reproducibility package")
    parser.add_argument("--config", default="config.yaml")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run = subparsers.add_parser("run", help="run the configured experiment matrix")
    run.add_argument("--data-dir", default="data")
    run.add_argument("--output", default="results/blind_runs.csv")
    run.add_argument("--resume", action="store_true")
    run.add_argument("--evaluations", type=int)
    run.add_argument("--seeds", help="comma-separated seed override")
    run.add_argument("--topologies", help="comma-separated topology override")
    run.add_argument("--k", help="comma-separated controller counts")
    run.add_argument("--algorithms", help="comma-separated algorithm names")

    analyze = subparsers.add_parser("analyze", help="summaries and confirmatory tests")
    analyze.add_argument("--input", default="results/blind_runs.csv")
    analyze.add_argument("--output-dir", default="results/analysis")

    plot = subparsers.add_parser("plot", help="publication-style objective plots")
    plot.add_argument("--input", default="results/blind_runs.csv")
    plot.add_argument("--output-dir", default="results/figures")

    args = parser.parse_args()
    config = load_config(args.config)
    if args.command == "run":
        updates = {}
        if args.evaluations:
            updates["evaluations"] = args.evaluations
        if args.seeds:
            updates["blind_seeds"] = tuple(int(x) for x in args.seeds.split(","))
        if args.topologies:
            updates["topologies"] = tuple(x.strip() for x in args.topologies.split(","))
        if args.k:
            updates["controller_counts"] = tuple(int(x) for x in args.k.split(","))
        if args.algorithms:
            updates["algorithms"] = tuple(x.strip() for x in args.algorithms.split(","))
        if updates:
            config = replace(config, **updates)
        path = run_study(config, args.data_dir, args.output, args.resume)
        print(path)
    elif args.command == "analyze":
        for name, path in analyze_file(args.input, args.output_dir).items():
            print(f"{name}: {path}")
    else:
        for path in plot_all(args.input, args.output_dir):
            print(path)


if __name__ == "__main__":
    main()

