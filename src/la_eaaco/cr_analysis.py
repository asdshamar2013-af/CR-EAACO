"""Pilot analysis: per-cell means, cell wins, seed-blocked Wilcoxon with Holm correction."""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

LOWER = ["cw_latency_ms", "load_imbalance", "expected_unserved", "worst_unserved", "p95_latency_ms", "mean_latency_ms"]
HIGHER = ["hypervolume", "normal_deadline_ok", "protection_n1_ok"]
PRIMARY = ["cw_latency_ms", "load_imbalance", "expected_unserved", "hypervolume"]


def holm(p):
    p = np.asarray(p); o = np.argsort(p); adj = np.empty_like(p); run = 0.0
    for r, i in enumerate(o):
        run = max(run, (len(p) - r) * p[i]); adj[i] = min(1.0, run)
    return adj


def analyse(df: pd.DataFrame, proposed="CR-EAACO"):
    out = {}
    cell = df.groupby(["topology", "K", "algorithm"])[LOWER + HIGHER].mean()
    out["cell_means"] = cell
    pooled = df.groupby("algorithm")[LOWER + HIGHER + ["runtime_s"]].mean()
    out["pooled"] = pooled
    rows = []
    for base in sorted(set(df.algorithm) - {proposed}):
        for m in PRIMARY:
            a = df[df.algorithm == proposed].set_index(["topology", "K", "seed"])[m]
            b = df[df.algorithm == base].set_index(["topology", "K", "seed"])[m]
            j = pd.concat([a, b], axis=1, keys=["p", "b"]).dropna()
            sign = 1 if m in HIGHER else -1
            rel = sign * (j.p - j.b) / j.b.abs().replace(0, np.nan)
            rel = rel.fillna(0.0)
            blocks = rel.groupby(level="seed").mean()
            try:
                p = wilcoxon(blocks.values).pvalue if np.any(blocks.values != 0) else 1.0
            except ValueError:
                p = 1.0
            cm = j.groupby(level=["topology", "K"]).mean()
            better = (sign * (cm.p - cm.b) > 1e-12).sum(); worse = (sign * (cm.p - cm.b) < -1e-12).sum()
            rows.append({"baseline": base, "metric": m, "median_rel_improvement_%": 100 * blocks.median(),
                         "mean_rel_improvement_%": 100 * blocks.mean(), "p_raw": p,
                         "cells_won": int(better), "cells_lost": int(worse), "cells": len(cm)})
    t = pd.DataFrame(rows)
    t["p_holm"] = holm(t.p_raw.values)
    out["tests"] = t
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
    df = pd.read_csv(sys.argv[1])
    r = analyse(df)
    print(r["pooled"].round(4).to_string()); print()
    print(r["tests"].round(4).to_string())
