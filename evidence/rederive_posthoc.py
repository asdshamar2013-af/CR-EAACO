"""Analysis of PROTOCOL.md addendum A (post hoc). Run from the repository root.

Writes manuscript/evidence/sec5_tables/posthoc_ff_tests.csv, posthoc_ff_pooled.csv, posthoc_sens.csv
and manuscript/evidence/derived_posthoc.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[2]
TAB = ROOT / "manuscript/evidence/sec5_tables"
KEY = ["network", "K", "seed"]
sys.path.insert(0, str(ROOT / "src"))
from la_eaaco.cr_analysis import holm  # noqa: E402

cr = pd.read_csv(ROOT / "results/blind/cr_runs.csv")
cr = cr[(cr.budget == 1000) & (cr.algorithm == "CR2-no-fswap")]
ph = pd.read_csv(ROOT / "results/posthoc/posthoc_runs.csv")
la = pd.read_csv(ROOT / "results/posthoc/la_eaaco_rescored.csv")
D = {}

MEAS = {"expected_unserved": -1, "protection_n1_ok": +1, "hypervolume": +1, "cw_latency_ms": -1, "load_imbalance": -1}


def rel(a, b, sign):
    r = sign * (a - b) / b.abs().replace(0, np.nan)
    r = r.where(~((a == 0) & (b == 0)), 0.0)
    return r.fillna(np.sign(sign * (a - b)))


def compare(P, B, meas, sign):
    j = pd.concat([P.set_index(KEY)[meas], B.set_index(KEY)[meas]], axis=1, keys=["a", "b"]).dropna()
    r = rel(j.a, j.b, sign)
    bl = r.groupby(level="seed").mean()
    p = float(wilcoxon(bl).pvalue) if (bl != 0).any() else 1.0
    cell = j.groupby(level=["network", "K"]).mean()
    d = sign * (cell.a - cell.b)
    return {"n_runs": len(j), "mean_rel_%": 100 * bl.mean(), "sd_rel_%": 100 * bl.std(), "p_raw": p,
            "cells_won": int((d > 1e-12).sum()), "cells_tied": int((d.abs() <= 1e-12).sum()),
            "cells_lost": int((d < -1e-12).sum()), "proposed_mean": float(j.a.mean()), "baseline_mean": float(j.b.mean())}


# ---- A1: failure-foresight-type formulations --------------------------------
rows = []
for ff in ["FF-W", "FF-U"]:
    B = ph[(ph.kind == "ff") & (ph.setting == ff)]
    for m, s in MEAS.items():
        rows.append({"baseline": ff, "measure": m, **compare(cr, B, m, s)})
t = pd.DataFrame(rows)
t["p_holm"] = holm(t.p_raw.values)
t["significant"] = t.p_holm < 0.05
t.to_csv(TAB / "posthoc_ff_tests.csv", index=False)
pool = pd.concat([cr.assign(setting="CR-EAACO"), ph[ph.kind == "ff"]]).groupby("setting")[
    ["feasible", "hypervolume", "cw_latency_ms", "load_imbalance", "expected_unserved", "protection_n1_ok"]].mean()
pool["runtime_median_s"] = pd.concat([cr.assign(setting="CR-EAACO"), ph[ph.kind == "ff"]]).groupby("setting").runtime_s.median()
pool.to_csv(TAB / "posthoc_ff_pooled.csv")
D["ff_tests"] = t.round(6).to_dict(orient="records")
D["ff_pooled"] = pool.round(6).to_dict(orient="index")
D["ff_runs"] = {k: int(v) for k, v in ph[ph.kind == "ff"].groupby("setting").size().items()}

# ---- A2: sensitivity ----------------------------------------------------------
sub = cr[cr.network.isin(la.network.unique()) & cr.K.isin(la.K.unique()) & cr.seed.isin(la.seed.unique())]
srows = []
for setting in ["base", "W-low", "W-high", "Q-tight", "Q-loose", "Rn-1.10", "Re-1.10", "Re-1.50"]:
    P = sub if setting == "base" else ph[(ph.kind == "sens") & (ph.setting == setting)]
    B = la[la.setting == setting]
    c = compare(P, B, "expected_unserved", -1)
    ps = compare(P, B, "protection_n1_ok", +1)
    srows.append({"setting": setting, "runs": c["n_runs"], "f3_cr": c["proposed_mean"], "f3_la": c["baseline_mean"],
                  "f3_rel_%": c["mean_rel_%"], "f3_sd_%": c["sd_rel_%"], "f3_p": c["p_raw"],
                  "f3_cells_won": c["cells_won"], "f3_cells_lost": c["cells_lost"],
                  "prot_cr": ps["proposed_mean"], "prot_la": ps["baseline_mean"],
                  "feas_cr": float(P.feasible.mean()), "feas_la": float(B.feasible.mean())})
s = pd.DataFrame(srows)
s.to_csv(TAB / "posthoc_sens.csv", index=False)
D["sens"] = s.round(6).to_dict(orient="records")
(ROOT / "manuscript/evidence/derived_posthoc.json").write_text(json.dumps(D, indent=1, default=float))
pd.set_option("display.width", 220)
print(t.round(4).to_string())
print(pool.round(4).to_string())
print(s.round(4).to_string())
