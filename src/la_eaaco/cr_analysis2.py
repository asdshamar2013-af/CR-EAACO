"""v2 analysis: per budget, proposed vs each method; seed-blocked Wilcoxon + Holm."""
import sys
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
from .cr_analysis import holm

METRICS = {"hypervolume": +1, "cw_latency_ms": -1, "load_imbalance": -1, "expected_unserved": -1}


def compare(df, proposed, budget):
    d = df[df.budget == budget]
    rows = []
    for base in sorted(set(d.algorithm) - {proposed}):
        for m, sign in METRICS.items():
            a = d[d.algorithm == proposed].set_index(["network", "K", "seed"])[m]
            b = d[d.algorithm == base].set_index(["network", "K", "seed"])[m]
            j = pd.concat([a, b], axis=1, keys=["p", "b"]).dropna()
            rel = (sign * (j.p - j.b) / j.b.abs().replace(0, np.nan)).fillna(0.0)
            blocks = rel.groupby(level="seed").mean()
            p = wilcoxon(blocks.values).pvalue if np.any(blocks.values != 0) and len(blocks) > 1 else 1.0
            cm = j.groupby(level=["network", "K"]).mean()
            rows.append({"vs": base, "metric": m, "mean_%": 100 * blocks.mean(), "p_raw": p,
                         "won": int((sign * (cm.p - cm.b) > 1e-12).sum()), "lost": int((sign * (cm.p - cm.b) < -1e-12).sum()),
                         "cells": len(cm)})
    t = pd.DataFrame(rows); t["p_holm"] = holm(t.p_raw.values)
    return t


if __name__ == "__main__":
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
    df = pd.read_csv(sys.argv[1]); proposed = sys.argv[2]
    for b in sorted(df.budget.unique()):
        print(f"=== budget {b}")
        print(df[df.budget == b].groupby("algorithm")[["feasible", "hypervolume", "cw_latency_ms", "load_imbalance",
              "expected_unserved", "protection_n1_ok", "runtime_s"]].mean().round(4).to_string())
        if len(sys.argv) > 3:
            print(compare(df, proposed, b).round(4).to_string())
