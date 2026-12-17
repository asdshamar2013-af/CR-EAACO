from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, t, wilcoxon


QUALITY_METRICS = {
    "mean_latency_ms": "lower",
    "p95_latency_ms": "lower",
    "load_imbalance": "lower",
    "backup_latency_ms": "lower",
    "n1_resilience": "higher",
    "archive_hypervolume": "higher",
}


def validate_design(data: pd.DataFrame) -> dict[str, int]:
    keys = ["topology", "algorithm", "K", "seed"]
    numeric = list(QUALITY_METRICS) + ["runtime_s", "evaluations"]
    return {
        "rows": int(len(data)),
        "duplicate_keys": int(data.duplicated(keys).sum()),
        "nonfinite_values": int((~np.isfinite(data[numeric].to_numpy(float))).sum()),
        "design_cells": int(data[["topology", "algorithm", "K"]].drop_duplicates().shape[0]),
    }


def summarize(data: pd.DataFrame) -> pd.DataFrame:
    metrics = list(QUALITY_METRICS) + ["runtime_s"]
    grouped = data.groupby(["topology", "algorithm", "K"])
    pieces = []
    for keys, group in grouped:
        row = dict(zip(["topology", "algorithm", "K"], keys))
        row["n"] = len(group)
        for metric in metrics:
            values = group[metric].to_numpy(float)
            row[f"{metric}_mean"] = float(values.mean())
            row[f"{metric}_sd"] = float(values.std(ddof=1)) if len(values) > 1 else 0.0
            row[f"{metric}_ci95"] = (
                float(t.ppf(0.975, len(values) - 1) * values.std(ddof=1) / np.sqrt(len(values)))
                if len(values) > 1 else 0.0
            )
        pieces.append(row)
    return pd.DataFrame(pieces)


def _rank_biserial(values: np.ndarray) -> float:
    nonzero = values[~np.isclose(values, 0.0)]
    if not len(nonzero):
        return 0.0
    ranks = rankdata(np.abs(nonzero))
    positive = float(ranks[nonzero > 0].sum())
    negative = float(ranks[nonzero < 0].sum())
    return (positive - negative) / (positive + negative)


def _holm_adjust(p_values: list[float]) -> list[float]:
    order = np.argsort(p_values)
    adjusted = np.empty(len(p_values), dtype=float)
    running = 0.0
    total = len(p_values)
    for rank, index in enumerate(order):
        running = max(running, min(1.0, (total - rank) * p_values[index]))
        adjusted[index] = running
    return adjusted.tolist()


def seed_blocked_tests(data: pd.DataFrame, proposed: str = "LA-EAACO") -> pd.DataFrame:
    tests: list[dict] = []
    baselines = sorted(set(data["algorithm"]) - {proposed})
    cell_keys = ["topology", "K", "seed"]
    proposed_data = data[data.algorithm == proposed].set_index(cell_keys)
    for baseline in baselines:
        baseline_data = data[data.algorithm == baseline].set_index(cell_keys)
        common = proposed_data.index.intersection(baseline_data.index)
        for metric, direction in QUALITY_METRICS.items():
            p_values = proposed_data.loc[common, metric].to_numpy(float)
            b_values = baseline_data.loc[common, metric].to_numpy(float)
            if direction == "lower":
                relative = (b_values - p_values) / (np.abs(b_values) + 1e-12)
            else:
                relative = (p_values - b_values) / (np.abs(b_values) + 1e-12)
            frame = pd.DataFrame(
                {
                    "topology": [idx[0] for idx in common],
                    "K": [idx[1] for idx in common],
                    "seed": [idx[2] for idx in common],
                    "relative": relative,
                }
            )
            seed_summary = frame.groupby("seed")["relative"].mean().sort_index().to_numpy()
            try:
                statistic, p_raw = wilcoxon(
                    seed_summary,
                    zero_method="pratt",
                    alternative="two-sided",
                    method="auto",
                    correction=True,
                )
            except ValueError:
                statistic, p_raw = 0.0, 1.0
            cell_mean = frame.groupby(["topology", "K"])["relative"].mean()
            tests.append(
                {
                    "baseline": baseline,
                    "metric": metric,
                    "direction": direction,
                    "n_seed_blocks": len(seed_summary),
                    "statistic": float(statistic),
                    "p_raw": float(p_raw),
                    "median_relative_improvement": float(np.median(seed_summary)),
                    "rank_biserial": _rank_biserial(seed_summary),
                    "cells_won": int((cell_mean > 1e-12).sum()),
                    "cells_tied": int(np.isclose(cell_mean, 0.0, atol=1e-12).sum()),
                    "cells_lost": int((cell_mean < -1e-12).sum()),
                }
            )
    adjusted = _holm_adjust([row["p_raw"] for row in tests])
    for row, value in zip(tests, adjusted):
        row["p_holm"] = value
        row["significant_0_05"] = value < 0.05
    return pd.DataFrame(tests)


def analyze_file(input_csv: str | Path, output_dir: str | Path) -> dict[str, Path]:
    data = pd.read_csv(input_csv)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    summary = summarize(data)
    tests = seed_blocked_tests(data)
    summary_path = output_dir / "summary_by_topology_algorithm_k.csv"
    tests_path = output_dir / "seed_blocked_wilcoxon_holm.csv"
    integrity_path = output_dir / "integrity_report.csv"
    summary.to_csv(summary_path, index=False)
    tests.to_csv(tests_path, index=False)
    pd.DataFrame([validate_design(data)]).to_csv(integrity_path, index=False)
    return {"summary": summary_path, "tests": tests_path, "integrity": integrity_path}

