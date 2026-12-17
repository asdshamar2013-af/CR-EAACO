from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .analysis import QUALITY_METRICS, summarize


LABELS = {
    "mean_latency_ms": "Mean latency (ms)",
    "p95_latency_ms": "P95 latency (ms)",
    "load_imbalance": "Load imbalance index",
    "backup_latency_ms": "Backup latency (ms)",
    "n1_resilience": "Strict N-1 resilience",
    "archive_hypervolume": "Archive hypervolume",
    "runtime_s": "Runtime (s)",
}


def plot_all(input_csv: str | Path, output_dir: str | Path) -> list[Path]:
    data = pd.read_csv(input_csv)
    summary = summarize(data)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    algorithms = list(dict.fromkeys(data.algorithm))
    palette = {name: plt.cm.tab10(i % 10) for i, name in enumerate(algorithms)}
    outputs: list[Path] = []
    for metric in list(QUALITY_METRICS) + ["runtime_s"]:
        figure, axes = plt.subplots(1, len(data.topology.unique()), figsize=(13.2, 5.4), squeeze=False)
        for axis, topology in zip(axes[0], sorted(data.topology.unique())):
            for algorithm in algorithms:
                rows = summary[(summary.topology == topology) & (summary.algorithm == algorithm)].sort_values("K")
                axis.errorbar(
                    rows.K,
                    rows[f"{metric}_mean"],
                    yerr=rows[f"{metric}_ci95"],
                    label=algorithm,
                    color=palette[algorithm],
                    marker="*" if algorithm == "LA-EAACO" else "o",
                    linewidth=2.4 if algorithm == "LA-EAACO" else 1.1,
                    markersize=7 if algorithm == "LA-EAACO" else 3.5,
                    capsize=2,
                )
            axis.set_title(topology, fontweight="bold")
            axis.set_xlabel("Fixed controller count K")
            axis.set_ylabel(LABELS[metric])
            axis.grid(alpha=0.25)
        handles, labels = axes[0, 0].get_legend_handles_labels()
        figure.legend(handles, labels, loc="lower center", ncol=5, frameon=False)
        figure.tight_layout(rect=(0, 0.14, 1, 1))
        path = output_dir / f"{metric}.png"
        figure.savefig(path, dpi=300, bbox_inches="tight")
        plt.close(figure)
        outputs.append(path)
    return outputs

