"""Confirmatory analysis of the frozen blind study (PROTOCOL.md, 'Confirmatory analysis').

python -m la_eaaco.cr_confirm --cr cr_runs.csv --pub published_runs.csv --ilp ilp.csv --out results/blind_analysis
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, wilcoxon

from .cr_analysis import holm

PROPOSED = "CR2"
PRIMARY_BASELINES = ["NSGA-II", "MOEA/D", "SMS-EMOA", "SA-RF", "LA-EAACO", "LA-EAACO (published objectives)"]
MEASURES = {"hypervolume": +1, "expected_unserved": -1, "cw_latency_ms": -1, "load_imbalance": -1}
KEY = ["network", "K", "seed"]


def load(cr_path, pub_path):
    cr = pd.read_csv(cr_path)
    pub = pd.read_csv(pub_path)
    pub = pub.assign(budget=1000, algorithm=pub.algorithm + " (published objectives)")
    return cr, pub


def paired_relative(df, a, b, m, sign):
    x = df[df.algorithm == a].set_index(KEY)[m]
    y = df[df.algorithm == b].set_index(KEY)[m]
    j = pd.concat([x, y], axis=1, keys=["a", "b"]).dropna()
    rel = sign * (j.a - j.b) / j.b.abs().replace(0, np.nan)
    rel = rel.where(~((j.a == 0) & (j.b == 0)), 0.0)          # both zero -> no difference
    rel = rel.fillna(np.sign(sign * (j.a - j.b)))             # baseline zero, proposed not -> +-1
    return j, rel


def confirm(cr, pub, proposed=PROPOSED):
    d = pd.concat([cr[cr.budget == 1000], pub], ignore_index=True)
    rows = []
    for b in PRIMARY_BASELINES:
        for m, sign in MEASURES.items():
            j, rel = paired_relative(d, proposed, b, m, sign)
            blocks = rel.groupby(level="seed").mean()
            nz = blocks[blocks != 0]
            if len(nz):
                res = wilcoxon(blocks.values, zero_method="wilcox")
                p = float(res.pvalue)
                r = blocks.rank()
                ranks = np.abs(nz).rank()
                rb = float((ranks[nz > 0].sum() - ranks[nz < 0].sum()) / ranks.sum())
            else:
                p, rb = 1.0, 0.0
            cell = j.groupby(level=["network", "K"]).mean()
            diff = sign * (cell.a - cell.b)
            rows.append({"baseline": b, "measure": m, "n_seeds": len(blocks), "n_cells": len(cell),
                         "mean_rel_%": 100 * blocks.mean(), "median_rel_%": 100 * blocks.median(),
                         "rank_biserial": rb, "p_raw": p,
                         "cells_won": int((diff > 1e-12).sum()), "cells_tied": int((diff.abs() <= 1e-12).sum()),
                         "cells_lost": int((diff < -1e-12).sum()),
                         "proposed_mean": float(j.a.mean()), "baseline_mean": float(j.b.mean())})
    t = pd.DataFrame(rows)
    t["p_holm"] = holm(t.p_raw.values)
    t["significant_0.05"] = t.p_holm < 0.05
    return t


def descriptive(cr, pub, ilp):
    out = {}
    cols = ["feasible", "hypervolume", "cw_latency_ms", "load_imbalance", "expected_unserved",
            "worst_unserved", "protection_n1_ok", "normal_deadline_ok", "runtime_s"]
    out["pooled_by_budget"] = cr.groupby(["budget", "algorithm"])[cols].mean()
    out["published_pooled"] = pub.groupby("algorithm")[cols].mean()
    d = pd.concat([cr[cr.budget == 1000], pub], ignore_index=True)
    out["per_network_1000"] = d.groupby(["network", "algorithm"])[["hypervolume", "expected_unserved",
                                                                    "cw_latency_ms", "feasible"]].mean()
    # Friedman ranks on hypervolume over network-K-seed blocks (1000 evaluations)
    piv = d.pivot_table(index=KEY, columns="algorithm", values="hypervolume").dropna()
    ranks = piv.rank(axis=1, ascending=False).mean().sort_values()
    stat, p = friedmanchisquare(*[piv[c].values for c in piv.columns])
    out["friedman_hv"] = pd.DataFrame({"mean_rank": ranks}).assign(friedman_chi2=stat, friedman_p=p)
    if ilp is not None and len(ilp):
        m = cr.merge(ilp[KEY + ["f1_opt", "f1_status"]], on=KEY)
        m = m[(m.f1_status == 0) & m.best_cw_latency_ms.notna()]
        m["gap_%"] = 100 * (m.best_cw_latency_ms - m.f1_opt) / m.f1_opt
        out["ilp_gap"] = m.groupby(["budget", "algorithm"])["gap_%"].agg(["mean", "median", "max", "count"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cr", required=True); ap.add_argument("--pub", required=True)
    ap.add_argument("--ilp"); ap.add_argument("--out", default="results/blind_analysis")
    ap.add_argument("--proposed", default=PROPOSED)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cr, pub = load(a.cr, a.pub)
    ilp = pd.read_csv(a.ilp) if a.ilp else None
    t = confirm(cr, pub, a.proposed)
    name = "confirmatory_tests.csv" if a.proposed == PROPOSED else f"secondary_tests_{a.proposed}.csv"
    t.to_csv(out / name, index=False)
    for name, df in descriptive(cr, pub, ilp).items():
        df.to_csv(out / f"{name}.csv")
    pd.set_option("display.width", 250)
    print(t.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
