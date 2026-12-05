"""Re-derive every Section 5 number from the raw blind-study and ns-3 files.

Run from the repository root:  python manuscript/evidence/rederive_sec5.py
Writes manuscript/evidence/derived_sec5.json and manuscript/evidence/sec5_tables/*.csv.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "manuscript" / "evidence"
TAB = OUT / "sec5_tables"
TAB.mkdir(exist_ok=True)
KEY = ["network", "K", "seed"]
NETS = ["case14", "case39", "case118", "case300", "Abilene", "GEANT", "HiberniaGlobal", "Deltacom",
        "Ion", "Chinanet"]
PRES = "CR2-no-fswap"
NAMES = {"CR2-no-fswap": "CR-EAACO", "CR2": "CR-EAACO+FS", "CR-EAACO": "CR-EAACO (v1 search)",
         "LA-EAACO": "LA-EAACO (CR model)", "LA-EAACO (published objectives)": "LA-EAACO"}

cr = pd.read_csv(ROOT / "results/blind/cr_runs.csv")
pub = pd.read_csv(ROOT / "results/blind/published_runs.csv")
pub["algorithm"] = pub.algorithm + " (published objectives)"
ilp = pd.read_csv(ROOT / "results/blind/ilp.csv")
emu = pd.read_csv(ROOT / "results/emulation/emulation_runs.csv")
c1000 = cr[cr.budget == 1000]
D: dict = {}

# ---------------------------------------------------------------- A. networks -
import sys
sys.path.insert(0, str(ROOT / "src"))
import os
os.chdir(ROOT)
from la_eaaco.cr_topology import load_network  # noqa: E402
from la_eaaco.cr_model import service_classes  # noqa: E402

rows = []
for n in NETS:
    t = load_network("data", n)
    dist = t.distances
    nn = len(dist)
    if n.startswith("case"):
        from la_eaaco.topology import parse_matpower_matrix
        br = parse_matpower_matrix(Path("data", f"{n}.m").read_text(), "branch")
        edges = {tuple(sorted((int(r[0]), int(r[1])))) for r in br if int(r[10]) == 1}
        ne = len(edges)
    else:
        ne = None
    cls = service_classes(t)
    ks = sorted(c1000[c1000.network == n].K.unique())
    off = dist[~np.eye(nn, dtype=bool)]
    rows.append({"network": n, "n": nn, "edges": ne, "m": len(t.candidates),
                 "protection": int((cls == 0).sum()), "der": int((cls == 1).sum()), "monitoring": int((cls == 2).sum()),
                 "K_min": int(min(ks)), "K_max": int(max(ks)), "cells": len(ks), "mean_cost_ms": float(off.mean())})
net = pd.DataFrame(rows)
# edges of communication networks: largest connected component after cleaning
import networkx as nx  # noqa: E402
from la_eaaco.cr_topology import ZOO, SNDLIB, _read_zoo, _read_sndlib  # noqa: E402
for i, r in net.iterrows():
    if r.edges is None or (isinstance(r.edges, float) and np.isnan(r.edges)):
        g, _ = _read_zoo(Path("data", ZOO[r.network])) if r.network in ZOO else _read_sndlib(Path("data", SNDLIB[r.network]))
        g = g.subgraph(max(nx.connected_components(g), key=len))
        net.loc[i, "edges"] = g.number_of_edges()
net.to_csv(TAB / "networks.csv", index=False)
D["networks"] = net.to_dict(orient="records")
D["cells_total"] = int(net.cells.sum())

# -------------------------------------------------- B. pooled means at 1000 --
def pooled(df):
    g = df.groupby("algorithm")
    return pd.DataFrame({"feasible": g.feasible.mean(), "hypervolume": g.hypervolume.mean(),
                         "cw_latency_ms": g.cw_latency_ms.mean(), "load_imbalance": g.load_imbalance.mean(),
                         "expected_unserved": g.expected_unserved.mean(), "protection_n1_ok": g.protection_n1_ok.mean(),
                         "normal_deadline_ok": g.normal_deadline_ok.mean(),
                         "runtime_median_s": g.runtime_s.median(), "runs": g.size()})

pc = pooled(c1000)
pp = pooled(pub)
# seed-block dispersion of hypervolume (sd over 30 seed means)
for df, p in ((c1000, pc), (pub, pp)):
    sb = df.groupby(["algorithm", "seed"]).hypervolume.mean().groupby("algorithm").std()
    p["hv_seed_sd"] = sb
    sb3 = df.groupby(["algorithm", "seed"]).expected_unserved.mean().groupby("algorithm").std()
    p["f3_seed_sd"] = sb3
# ILP gap (best archived feasible f1 vs proven optimum)
m = cr.merge(ilp[KEY + ["f1_opt", "f1_status"]], on=KEY)
m = m[(m.f1_status == 0) & m.best_cw_latency_ms.notna()].copy()
m["gap"] = 100 * (m.best_cw_latency_ms - m.f1_opt) / m.f1_opt
gap = m.groupby(["budget", "algorithm"]).gap.median().unstack(0)
pc["ilp_gap_median_%"] = gap[1000]
pc.to_csv(TAB / "pooled_cr_1000.csv")
pp.to_csv(TAB / "pooled_original_1000.csv")
D["pooled_cr"] = pc.round(6).to_dict(orient="index")
D["pooled_original"] = pp.round(6).to_dict(orient="index")
D["ilp_gap_by_budget"] = gap.round(4).to_dict(orient="index")
m.to_csv(TAB / "ilp_gap_runs.csv", index=False)
gk = m[m.budget == 1000].groupby(["algorithm", "K"]).gap.median().unstack(0)
gk.to_csv(TAB / "ilp_gap_by_K.csv")
D["ilp_status"] = ilp.f1_status.value_counts().to_dict()
D["ilp_infeasible_share"] = float((ilp.f1_status == 2).mean())
D["ilp_opt_seconds_median"] = float(ilp[ilp.f1_status == 0].f1_seconds.median())

# --------------------------------------------- C. budget (anytime) behaviour --
bud = cr.groupby(["budget", "algorithm"]).agg(hypervolume=("hypervolume", "mean"),
                                             cw_latency_ms=("cw_latency_ms", "mean"),
                                             expected_unserved=("expected_unserved", "mean"),
                                             feasible=("feasible", "mean")).reset_index()
bud.to_csv(TAB / "budget.csv", index=False)
D["budget"] = {f"{r.algorithm}@{r.budget}": [round(r.hypervolume, 4), round(r.cw_latency_ms, 3),
                                              round(r.expected_unserved, 5)] for r in bud.itertuples()}

# ------------------------------------------ D. formulation effect, both feasible --
lp = pub[pub.algorithm == "LA-EAACO (published objectives)"].set_index(KEY)
for prop in (PRES, "CR2"):
    pr = c1000[c1000.algorithm == prop].set_index(KEY)
    j = pr.join(lp, lsuffix="_p", rsuffix="_b", how="inner")
    both = (j.feasible_p == 1) & (j.feasible_b == 1)
    only_p = (j.feasible_p == 1) & (j.feasible_b == 0)
    only_b = (j.feasible_p == 0) & (j.feasible_b == 1)
    rel = -(j.cw_latency_ms_p - j.cw_latency_ms_b) / j.cw_latency_ms_b
    blocks = rel[both].groupby(level="seed").mean()
    relf3 = -(j.expected_unserved_p - j.expected_unserved_b) / j.expected_unserved_b.replace(0, np.nan)
    b3 = relf3[both].groupby(level="seed").mean()
    D[f"formulation_{prop}"] = {
        "runs": int(len(j)), "both_feasible_share": float(both.mean()),
        "only_proposed_feasible_share": float(only_p.mean()), "only_original_feasible_share": float(only_b.mean()),
        "latency_rel_both_%": float(100 * blocks.mean()), "latency_rel_both_p": float(wilcoxon(blocks).pvalue),
        "unserved_rel_both_%": float(100 * b3.mean()), "unserved_rel_both_p": float(wilcoxon(b3.dropna()).pvalue),
        "protection_survival_p": float(j.protection_n1_ok_p.mean()), "protection_survival_b": float(j.protection_n1_ok_b.mean()),
    }

# ---------------------------------------------------- E. confirmatory, sd ----
conf = pd.read_csv(ROOT / "results/blind_analysis/confirmatory_tests.csv")
sec = pd.read_csv(ROOT / "results/blind_analysis/secondary_tests_CR2-no-fswap.csv")
MEAS = {"hypervolume": +1, "expected_unserved": -1, "cw_latency_ms": -1, "load_imbalance": -1}
allr = pd.concat([c1000, pub])
sds = []
for prop in (PRES, "CR2"):
    for b in conf.baseline.unique():
        for meas, sign in MEAS.items():
            x = allr[allr.algorithm == prop].set_index(KEY)[meas]
            y = allr[allr.algorithm == b].set_index(KEY)[meas]
            jj = pd.concat([x, y], axis=1, keys=["a", "b"]).dropna()
            rel = sign * (jj.a - jj.b) / jj.b.abs().replace(0, np.nan)
            rel = rel.where(~((jj.a == 0) & (jj.b == 0)), 0.0).fillna(np.sign(sign * (jj.a - jj.b)))
            bl = rel.groupby(level="seed").mean()
            sds.append({"proposed": prop, "baseline": b, "measure": meas,
                        "mean_rel_%": 100 * bl.mean(), "sd_rel_%": 100 * bl.std()})
sd = pd.DataFrame(sds)
sd.to_csv(TAB / "tests_with_sd.csv", index=False)
D["tests_sd"] = {f"{r.proposed}|{r.baseline}|{r.measure}": [round(r._4, 3), round(r._5, 3)] for r in sd.itertuples()}

# ------------------------------------------------- F. per network ------------
sel = ["CR2-no-fswap", "LA-EAACO", "LA-EAACO (published objectives)", "MOEA/D", "NSGA-II", "SA-RF"]
pn = allr[allr.algorithm.isin(sel)].groupby(["network", "algorithm"])[
    ["expected_unserved", "protection_n1_ok", "hypervolume", "cw_latency_ms", "feasible"]].mean().reset_index()
pn.to_csv(TAB / "per_network.csv", index=False)
rt = allr[allr.algorithm.isin(sel + ["SMS-EMOA"])].groupby(["network", "algorithm"]).runtime_s.median().unstack()
rt = rt.loc[NETS]
rt.to_csv(TAB / "runtime_by_network.csv")
D["runtime_by_network"] = rt.round(3).to_dict(orient="index")

# --------------------------------------------------------------- G. ns-3 -----
emu["phase"] = np.where(emu.scenario == "normal", "normal", "failure")
es = emu.groupby(["phase", "algorithm"])[["cw_delay_ms", "p95_delay_ms", "loss_rate", "cw_deadline_met",
                                         "protection_deadline_met"]].mean()
es.to_csv(TAB / "ns3_summary.csv")
D["ns3"] = {f"{a}|{b}": [round(v, 4) for v in r] for (a, b), r in zip(es.index, es.values)}
D["ns3_runs"] = int(len(emu))
D["ns3_cases"] = int(emu.groupby(["network", "seed", "algorithm"]).ngroups)

# ------------------------------------------------------------ H. friedman -----
fr = pd.read_csv(ROOT / "results/blind_analysis/friedman_hv.csv")
D["friedman"] = fr.set_index("algorithm").mean_rank.round(3).to_dict()

(OUT / "derived_sec5.json").write_text(json.dumps(D, indent=1, default=float))
print(net.to_string())
print(pc.round(4).to_string())
print(pp.round(4).to_string())
print(json.dumps({k: D[k] for k in ("formulation_CR2-no-fswap", "formulation_CR2", "ilp_status",
                                    "ilp_infeasible_share", "ilp_opt_seconds_median", "ns3_runs", "ns3_cases")}, indent=1))
print(rt.round(2).to_string())
print(gk.round(2).to_string())
