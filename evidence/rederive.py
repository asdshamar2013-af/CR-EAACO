"""Re-derive every manuscript number from the raw result files.

Run from the repository root:  python manuscript/evidence/rederive.py
Writes manuscript/evidence/verified.md and manuscript/evidence/derived.json.
Claims are the quantitative statements of the technical report (pilot report doc,
sections 'Blind study results' and 'Packet-level check'), plus the presented-variant
(CR2-no-fswap) secondary statistics needed by the paper.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, wilcoxon

sys.path.insert(0, "src")
from la_eaaco.cr_confirm import confirm  # noqa: E402

R = Path("results")
cr = pd.read_csv(R / "blind/cr_runs.csv")
pub = pd.read_csv(R / "blind/published_runs.csv")
ilp = pd.read_csv(R / "blind/ilp.csv")
emu = pd.read_csv(R / "emulation/emulation_runs.csv")
pubn = pub.assign(budget=1000, algorithm=pub.algorithm + " (published objectives)")
KEY = ["network", "K", "seed"]
c1000 = cr[cr.budget == 1000]
allm = pd.concat([c1000, pubn], ignore_index=True)
D: dict[str, float] = {}

# --- design counts -------------------------------------------------------------
D["n_cells"] = c1000.groupby(["network", "K"]).ngroups
D["n_networks"] = c1000.network.nunique()
D["n_seeds"] = c1000.seed.nunique()
D["n_cr_runs"] = len(c1000)
D["n_pub_runs"] = len(pub)
D["n_ilp"] = len(ilp)
D["ilp_optimal"] = int((ilp.f1_status == 0).sum())
D["ilp_timelimit"] = int((ilp.f1_status == 1).sum())
D["ilp_infeasible"] = int((ilp.f1_status == 2).sum())

# --- confirmatory tests ----------------------------------------------------------
for prop, tag in [("CR2", "fs"), ("CR2-no-fswap", "cr")]:
    t = confirm(cr, pubn.assign(algorithm=pub.algorithm + " (published objectives)"), prop)
    for _, r in t.iterrows():
        k = f"{tag}|{r.baseline}|{r.measure}"
        D[k + "|rel"] = round(r["mean_rel_%"], 2)
        D[k + "|pholm"] = float(r.p_holm)
        D[k + "|won"] = int(r.cells_won); D[k + "|lost"] = int(r.cells_lost)

# --- pooled descriptive at 1000 -----------------------------------------------------
pooled = allm.groupby("algorithm")[["feasible", "hypervolume", "cw_latency_ms", "load_imbalance",
                                     "expected_unserved", "protection_n1_ok", "runtime_s"]].mean()
for a, row in pooled.iterrows():
    for m, v in row.items():
        D[f"pooled|{a}|{m}"] = round(float(v), 4)

# --- latency vs published, feasible-both breakdown (post hoc) ------------------------
a = c1000[c1000.algorithm == "CR2"].set_index(KEY); b = pub[pub.algorithm == "LA-EAACO"].set_index(KEY)
j = a[["cw_latency_ms", "feasible"]].join(b[["cw_latency_ms", "feasible"]], rsuffix="_p")
both = j[(j.feasible == 1) & (j.feasible_p == 1)]
rel = -(both.cw_latency_ms - both.cw_latency_ms_p) / both.cw_latency_ms_p
bl = rel.groupby(level="seed").mean()
D["posthoc|both_feasible_share"] = round(len(both) / len(j), 3)
D["posthoc|pub_infeasible_cr_feasible_share"] = round(((j.feasible == 1) & (j.feasible_p == 0)).mean(), 3)
D["posthoc|lat_rel_both_feasible"] = round(100 * bl.mean(), 2)
D["posthoc|lat_p_both_feasible"] = float(wilcoxon(bl).pvalue)

# --- Friedman on hypervolume ----------------------------------------------------------
piv = allm.pivot_table(index=KEY, columns="algorithm", values="hypervolume").dropna()
ranks = piv.rank(axis=1, ascending=False).mean()
D["friedman_n_methods"] = piv.shape[1]
D["friedman_p"] = float(friedmanchisquare(*[piv[c].values for c in piv.columns]).pvalue)
cr_methods = [m for m in piv.columns if "published" not in m]
pub_methods = [m for m in piv.columns if "published" in m]
D["friedman_all_cr_above_all_pub"] = int(ranks[cr_methods].max() < ranks[pub_methods].min())
for m, v in ranks.items():
    D[f"rank|{m}"] = round(float(v), 3)

# --- ILP gaps -------------------------------------------------------------------------
m = c1000.merge(ilp[KEY + ["f1_opt", "f1_status"]], on=KEY)
m = m[(m.f1_status == 0) & m.best_cw_latency_ms.notna()]
m["gap"] = 100 * (m.best_cw_latency_ms - m.f1_opt) / m.f1_opt
for a_, g in m.groupby("algorithm"):
    D[f"ilpgap_median|{a_}"] = round(float(g.gap.median()), 2)
    D[f"ilpgap_n|{a_}"] = int(len(g))

# --- budgets ----------------------------------------------------------------------------
for bud in (250, 500):
    x = cr[cr.budget == bud].groupby("algorithm")[["cw_latency_ms", "expected_unserved", "hypervolume"]].mean()
    for a_, row in x.iterrows():
        for mm, v in row.items():
            D[f"b{bud}|{a_}|{mm}"] = round(float(v), 4)

# --- compute ---------------------------------------------------------------------------
D["pod_hours"] = round(2 * 3.295 + (13.74 - 13.24) + (13.90 - 13.24), 2)   # see results/blind/README.md

# --- ns-3 -------------------------------------------------------------------------------
emu["phase"] = np.where(emu.scenario == "normal", "normal", "failure")
D["ns3_runs"] = len(emu)
mets = ["cw_delay_ms", "p95_delay_ms", "loss_rate", "cw_deadline_met", "protection_deadline_met"]
g = emu.groupby(["phase", "algorithm"])[mets].mean()
for (ph, a_), row in g.iterrows():
    for mm, v in row.items():
        D[f"ns3|{ph}|{a_}|{mm}"] = round(float(v), 4)
f = emu[emu.phase == "failure"].groupby(["network", "seed", "algorithm"])[mets].mean().reset_index()
n = emu[emu.phase == "normal"][["network", "seed", "algorithm"] + mets]
for ph, df in [("normal", n), ("failure", f)]:
    P = df.pivot_table(index=["network", "seed"], columns="algorithm", values=mets)
    for bb in ["MOEA/D", "NSGA-II", "SA-RF", "LA-EAACO (published objectives)"]:
        for mm in mets:
            diff = (P[(mm, "CR2-no-fswap")] - P[(mm, bb)]).dropna()
            D[f"ns3p|{ph}|{bb}|{mm}"] = float(wilcoxon(diff).pvalue) if (diff != 0).any() else 1.0

Path("manuscript/evidence/derived.json").write_text(json.dumps(D, indent=1))

# --- claims from the technical report: claimed vs re-derived ---------------------------
def pct(x):
    return round(100 * x, 2)

C = [
    ("B1", "75 network-K cells", 75, D["n_cells"], 0),
    ("B2", "30 blind seeds", 30, D["n_seeds"], 0),
    ("B3", "29,250 CR-model runs", 29250, D["n_cr_runs"], 0),
    ("B4", "20,250 published-method runs", 20250, D["n_pub_runs"], 0),
    ("B5", "375 ILP references", 375, D["n_ilp"], 0),
    ("B6", "308 ILP optimal", 308, D["ilp_optimal"], 0),
    ("B7", "33 ILP time limit", 33, D["ilp_timelimit"], 0),
    ("B8", "34 ILP infeasible", 34, D["ilp_infeasible"], 0),
    ("T1", "CR2 vs LA-EAACO(pub) hypervolume +3.56%", 3.56, D["fs|LA-EAACO (published objectives)|hypervolume|rel"], 0.005),
    ("T2", "CR2 vs LA-EAACO(pub) unserved +11.77%", 11.77, D["fs|LA-EAACO (published objectives)|expected_unserved|rel"], 0.005),
    ("T3", "CR2 vs LA-EAACO(pub) latency -2.62%", -2.62, D["fs|LA-EAACO (published objectives)|cw_latency_ms|rel"], 0.005),
    ("T4", "CR2 vs LA-EAACO(pub) load imbalance +7.62%", 7.62, D["fs|LA-EAACO (published objectives)|load_imbalance|rel"], 0.005),
    ("T5", "CR2 vs NSGA-II latency +2.69%", 2.69, D["fs|NSGA-II|cw_latency_ms|rel"], 0.005),
    ("T6", "CR2 vs SMS-EMOA latency +2.69%", 2.69, D["fs|SMS-EMOA|cw_latency_ms|rel"], 0.005),
    ("T7", "CR2 vs SA-RF latency +1.24%", 1.24, D["fs|SA-RF|cw_latency_ms|rel"], 0.005),
    ("T8", "CR2 vs LA-EAACO(CR) latency +2.04%", 2.04, D["fs|LA-EAACO|cw_latency_ms|rel"], 0.005),
    ("T9", "CR2 vs MOEA/D latency +1.38%", 1.38, D["fs|MOEA/D|cw_latency_ms|rel"], 0.005),
    ("T10", "CR2 vs MOEA/D unserved -2.01%", -2.01, D["fs|MOEA/D|expected_unserved|rel"], 0.005),
    ("T11", "CR2 vs MOEA/D load imbalance -1.31%", -1.31, D["fs|MOEA/D|load_imbalance|rel"], 0.005),
    ("T12", "CR2 vs NSGA-II hypervolume -0.61% (n.s.)", -0.61, D["fs|NSGA-II|hypervolume|rel"], 0.005),
    ("T13", "CR2 vs SA-RF hypervolume -0.54% (n.s.)", -0.54, D["fs|SA-RF|hypervolume|rel"], 0.005),
    ("P1", "both-feasible share 78%", 0.78, D["posthoc|both_feasible_share"], 0.005),
    ("P2", "published infeasible while CR2 feasible 11%", 0.11, D["posthoc|pub_infeasible_cr_feasible_share"], 0.005),
    ("P3", "latency 5.0% lower when both feasible", 5.0, D["posthoc|lat_rel_both_feasible"], 0.05),
    ("D1", "protection survival CR2 0.595", 0.595, D["pooled|CR2|protection_n1_ok"], 0.0005),
    ("D2", "protection survival LA-EAACO(pub) 0.491", 0.491, D["pooled|LA-EAACO (published objectives)|protection_n1_ok"], 0.0005),
    ("D3", "all CR-model methods rank above all published (Friedman)", 1, D["friedman_all_cr_above_all_pub"], 0),
    ("D4", "ILP gap median CR2 0.99%", 0.99, D["ilpgap_median|CR2"], 0.005),
    ("D5", "ILP gap median SA-RF 1.76%", 1.76, D["ilpgap_median|SA-RF"], 0.005),
    ("D6", "ILP gap median MOEA/D 2.11%", 2.11, D["ilpgap_median|MOEA/D"], 0.005),
    ("D7", "ILP gap median NSGA-II 2.62%", 2.62, D["ilpgap_median|NSGA-II"], 0.005),
    ("D8", "ILP gap median SMS-EMOA 3.09%", 3.09, D["ilpgap_median|SMS-EMOA"], 0.005),
    ("D9", "250 evals CR2 latency 5.60 ms", 5.60, round(D["b250|CR2|cw_latency_ms"], 2), 0.005),
    ("D10", "plain decoder hypervolume 0.646", 0.646, round(D["pooled|CR2-plain-decoder|hypervolume"], 3), 0.0005),
    ("D11", "CR2 hypervolume 0.677", 0.677, round(D["pooled|CR2|hypervolume"], 3), 0.0005),
    ("D12", "no-fswap hypervolume 0.6777", 0.6777, D["pooled|CR2-no-fswap|hypervolume"], 0.00005),
    ("D13", "published feasibility 0.77-0.79 (min)", 0.77, round(min(v for k, v in D.items() if k.startswith("pooled|") and "published" in k and k.endswith("|feasible")), 2), 0.005),
    ("N1", "ns-3 600 simulations", 600, D["ns3_runs"], 0),
    ("N2", "ns-3 normal CW delay CR-EAACO 4.12 ms", 4.12, round(D["ns3|normal|CR2-no-fswap|cw_delay_ms"], 2), 0.005),
    ("N3", "ns-3 normal CW delay LA-EAACO(pub) 4.51 ms", 4.51, round(D["ns3|normal|LA-EAACO (published objectives)|cw_delay_ms"], 2), 0.005),
    ("N4", "ns-3 failure CW delay CR-EAACO 50.7 ms", 50.7, round(D["ns3|failure|CR2-no-fswap|cw_delay_ms"], 1), 0.05),
    ("N5", "ns-3 failure CW delay LA-EAACO(pub) 77.7 ms", 77.7, round(D["ns3|failure|LA-EAACO (published objectives)|cw_delay_ms"], 1), 0.05),
    ("N6", "ns-3 failure loss CR-EAACO 2.6%", 2.6, round(100 * D["ns3|failure|CR2-no-fswap|loss_rate"], 1), 0.05),
    ("N7", "ns-3 failure loss LA-EAACO(pub) 3.8%", 3.8, round(100 * D["ns3|failure|LA-EAACO (published objectives)|loss_rate"], 1), 0.05),
    ("N8", "ns-3 normal protection deadline CR 0.852 vs pub 0.678", 0.852, D["ns3|normal|CR2-no-fswap|protection_deadline_met"], 0.0005),
]
lines = ["# Verified numbers (re-derived from results/, this session)", "",
         "Command: `python manuscript/evidence/rederive.py` (repository root). All derived values: `derived.json`.", "",
         "| ID | Claim | Claimed | Re-derived | Verdict |", "| --- | --- | --- | --- | --- |"]
for cid, txt, claimed, got, tol in C:
    ok = abs(float(claimed) - float(got)) <= tol + 1e-12
    lines.append(f"| {cid} | {txt} | {claimed} | {got} | {'confirmed' if ok else 'corrected'} |")
Path("manuscript/evidence/verified.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
