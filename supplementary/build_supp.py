"""Build the Supplementary Material of the CR-EAACO article from the result files.

    python manuscript/supplementary/build_supp.py      # writes tables/*.tex, the data archive, then run make

Every table is generated from the run-level or aggregated CSVs in results/ and manuscript/evidence/;
nothing is typed by hand. Method labels follow the article (internal names in brackets in S8).
"""
import re
import shutil
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TAB = HERE / "tables"
TAB.mkdir(exist_ok=True)
EV = ROOT / "manuscript/evidence/sec5_tables"
BA = ROOT / "results/blind_analysis"

NETS = ["case14", "case39", "case118", "case300", "Abilene", "GEANT", "HiberniaGlobal", "Deltacom", "Ion", "Chinanet"]
NET_TEX = {"GEANT": r"G\'EANT", "HiberniaGlobal": "Hibernia"}
LABEL = {
    "CR2-no-fswap": r"\method{}", "CR2": r"\method{}+FS",
    "CR2-no-prescreen": r"\quad w/o pre-screening", "CR2-no-heur": r"\quad w/o criticality heuristic",
    "CR2-no-seeds": r"\quad w/o coverage seeds", "CR2-plain-decoder": r"\quad w/o failure-planned decoder",
    "CR-EAACO": r"\method{} (v1)", "LA-EAACO": "LA-EAACO (CR model)",
    "NSGA-II": "NSGA-II", "MOEA/D": "MOEA/D", "SMS-EMOA": "SMS-EMOA", "SA-RF": "SA-RF", "Random": "Random",
}
ORIG = ["LA-EAACO", "EAACO", "EAACO+", "EAACO++", "Standard-ACO", "ACO-CP", "HACA", "IACO-LB", "PSO-CPP"]
for o in ORIG:
    LABEL[f"{o} (published objectives)"] = f"{o} (orig.)"
ORDER = list(LABEL)  # proposed-model methods first, then original-objective methods
MEAS = {"hypervolume": "HV", "expected_unserved": "$f_3$", "cw_latency_ms": "$f_1$", "load_imbalance": "$f_2$"}


def lab(a):
    return LABEL.get(a, a)


def ordered(df, col="algorithm"):
    df = df[df[col].isin(ORDER)].copy()
    df["_o"] = df[col].map(ORDER.index)
    return df.sort_values("_o").drop(columns="_o")


def pfmt(p):
    if p < 1e-4:
        m, e = f"{p:.1e}".split("e")
        return rf"${m}\times10^{{{int(e)}}}$"
    return f"{p:.4f}" if p < 0.01 else f"{p:.3f}"


def write(name, body):
    (TAB / f"{name}.tex").write_text(body, encoding="utf-8")


def tabular(cols, rows, spec, group_breaks=()):
    out = [rf"\begin{{tabular}}{{@{{}}{spec}@{{}}}}", r"\toprule", " & ".join(cols) + r" \\", r"\midrule"]
    for i, r in enumerate(rows):
        if i in group_breaks:
            out.append(r"\midrule")
        out.append(" & ".join(r) + r" \\")
    out += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(out) + "\n"


def n_prop(df, col="algorithm"):
    return int(df[col].isin([a for a in ORDER if "(published" not in a]).sum())


# S2 per-network results (1,000 evaluations) ---------------------------------------------------
pn = ordered(pd.read_csv(BA / "per_network_1000.csv"))
for meas, dig, best in [("hypervolume", 3, max), ("expected_unserved", 4, min), ("cw_latency_ms", 2, min), ("feasible", 3, None)]:
    piv = pn.pivot_table(index="algorithm", columns="network", values=meas, sort=False)[NETS]
    piv = piv.loc[[a for a in ORDER if a in piv.index]]
    prop = [a for a in piv.index if "(published" not in a]
    rows = []
    for a in piv.index:
        cells = []
        for n in NETS:
            v = piv.loc[a, n]
            s = f"{v:.{dig}f}"
            if best is not None and a in prop and np.isclose(v, best(piv.loc[prop, n])):
                s = rf"\textbf{{{s}}}"
            cells.append(s)
        rows.append([lab(a)] + cells)
    write(f"S2_{meas}", tabular(["Method"] + [NET_TEX.get(n, n) for n in NETS], rows, "l" + "r" * len(NETS),
                                group_breaks=(len(prop),)))

# S3 statistical tests --------------------------------------------------------------------------
def tests_table(f, prop_col):
    d = pd.read_csv(f)
    rows = []
    for _, r in d.iterrows():
        rows.append([lab(r.baseline) if r.baseline in LABEL else lab(r.baseline + " (published objectives)")
                     if r.baseline + " (published objectives)" in LABEL else r.baseline,
                     MEAS[r.measure], f"{r['mean_rel_%']:+.2f}", f"{r['median_rel_%']:+.2f}", f"{r.rank_biserial:+.3f}",
                     f"{int(r.cells_won)}/{int(r.cells_tied)}/{int(r.cells_lost)}",
                     f"{r[prop_col]:.4g}", f"{r.baseline_mean:.4g}", pfmt(r.p_raw), pfmt(r.p_holm),
                     "yes" if r["significant_0.05"] else "no"])
    return tabular(["Baseline", "Measure", "Mean (\\%)", "Median (\\%)", "$r_{rb}$", "W/T/L", "Proposed", "Baseline",
                    "$p$", "$p_{\\mathrm{Holm}}$", "Sig."], rows, "llrrrcrrrrc")


conf = pd.read_csv(BA / "confirmatory_tests.csv")
# the confirmatory file names the original-objective LA-EAACO comparison by its internal label
write("S3_confirmatory", tests_table(BA / "confirmatory_tests.csv", "CR2_mean"))
write("S3_secondary", tests_table(BA / "secondary_tests_CR2-no-fswap.csv", "proposed_mean"))

ff = pd.read_csv(EV / "posthoc_ff_tests.csv")
rows = [[r.baseline, MEAS.get(r.measure, "Prot." if r.measure == "protection_n1_ok" else r.measure),
         f"{r['mean_rel_%']:+.2f}", f"{r['sd_rel_%']:.2f}", f"{int(r.cells_won)}/{int(r.cells_tied)}/{int(r.cells_lost)}",
         f"{r.proposed_mean:.4g}", f"{r.baseline_mean:.4g}", pfmt(r.p_raw), pfmt(r.p_holm), "yes" if r.significant else "no"]
        for _, r in ff.iterrows()]
write("S3_ff", tabular(["Baseline", "Measure", "Mean (\\%)", "SD (\\%)", "W/T/L", r"\method{}", "Baseline", "$p$",
                        "$p_{\\mathrm{Holm}}$", "Sig."], rows, "llrrcrrrrc"))

fr = ordered(pd.read_csv(BA / "friedman_hv.csv"))
chi, pv = fr.friedman_chi2.iloc[0], fr.friedman_p.iloc[0]
fr = fr.sort_values("mean_rank")
write("S3_friedman", tabular(["Rank", "Method", "Mean rank"],
                             [[str(i + 1), lab(r.algorithm).replace(r"\quad ", r"\method{}+FS "), f"{r.mean_rank:.2f}"]
                              for i, (_, r) in enumerate(fr.iterrows())], "rlr"))
(TAB / "S3_friedman_stat.tex").write_text("\\newcommand{\\friedstat}{" + f"$\\chi^2={chi:,.0f}$".replace(",", "{,}")
                                          + (", $p<10^{-15}$" if pv == 0 else f", $p={pfmt(pv)}$") + "}\n")

# S4 anytime results ------------------------------------------------------------------------------
pb = ordered(pd.read_csv(BA / "pooled_by_budget.csv"))
rows = []
for a in [x for x in ORDER if x in set(pb.algorithm)]:
    s = pb[pb.algorithm == a].set_index("budget")
    rows.append([lab(a)] + [f"{s.loc[b, 'hypervolume']:.4f}" for b in (250, 500, 1000)]
                + [f"{s.loc[b, 'expected_unserved']:.4f}" for b in (250, 500, 1000)]
                + [f"{s.loc[b, 'cw_latency_ms']:.3f}" for b in (250, 500, 1000)])
t = tabular(["Method"] + ["250", "500", "1,000"] * 3, rows, "l" + "r" * 9)
t = t.replace(r"\toprule", r"\toprule" + "\n" + r" & \multicolumn{3}{c}{HV} & \multicolumn{3}{c}{$f_3$} & \multicolumn{3}{c}{$f_1$ (ms)} \\"
              + "\n" + r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(l){8-10}", 1)
write("S4_budget", t)

# S5 optimality gaps ------------------------------------------------------------------------------
g = pd.read_csv(EV / "ilp_gap_runs.csv")
g = g[g.f1_status == 0] if g.f1_status.dtype != object else g[g.f1_status == "optimal"]
rows = []
for a in [x for x in ORDER if x in set(g.algorithm)]:
    s = g[g.algorithm == a]
    rows.append([lab(a)] + [f"{s[s.budget == b].gap.median():.2f}" for b in (250, 500, 1000)]
                + [f"{s[s.budget == 1000].gap.mean():.2f}", f"{s[s.budget == 1000].gap.quantile(0.9):.2f}",
                   f"{s[s.budget == 1000].gap.max():.1f}", f"{(s[s.budget == 1000].gap <= 1e-6).mean():.2f}"])
write("S5_gap_budget", tabular(["Method", "250", "500", "1,000", "Mean", "P90", "Max", "Opt."], rows, "l" + "r" * 7))
n_opt = g[(g.budget == 1000) & (g.algorithm == "CR2-no-fswap")].shape[0]
(TAB / "S5_nopt.tex").write_text(str(n_opt))
gk = g[g.budget == 1000].groupby(["K", "algorithm"]).gap.median().unstack(1)
sel = ["CR2-no-fswap", "CR2", "LA-EAACO", "NSGA-II", "MOEA/D", "SMS-EMOA", "SA-RF", "Random"]
cnt = g[(g.budget == 1000) & (g.algorithm == "CR2-no-fswap")].groupby("K").size()
write("S5_gap_K", tabular(["$K$", "Inst."] + [lab(a) for a in sel],
                          [[str(k), str(cnt.get(k, 0))] + [f"{gk.loc[k, a]:.2f}" for a in sel] for k in gk.index],
                          "rr" + "r" * len(sel)))

# S6 run time -------------------------------------------------------------------------------------
rt = pd.read_csv(EV / "runtime_by_network.csv").set_index("network").loc[NETS]
cols = [c for c in ["CR2-no-fswap", "LA-EAACO", "NSGA-II", "MOEA/D", "SMS-EMOA", "SA-RF", "LA-EAACO (published objectives)"] if c in rt]
write("S6_runtime", tabular(["Network"] + [lab(c) for c in cols],
                            [[NET_TEX.get(n, n)] + [f"{rt.loc[n, c]:.2f}" for c in cols] for n in NETS], "l" + "r" * len(cols)))

# S7 ns-3 -----------------------------------------------------------------------------------------
EMU = {"CR2-no-fswap": r"\method{}", "LA-EAACO (published objectives)": "LA-EAACO (orig.)"}
def emu_rows(df, key):
    rows = []
    for _, r in df.iterrows():
        rows.append(([NET_TEX.get(r[key], r[key])] if key else [])
                    + [EMU.get(r.algorithm, r.algorithm), f"{r.cw_delay_ms:.2f}", f"{r.p95_delay_ms:.2f}",
                       f"{r.loss_rate:.4f}", f"{r.cw_deadline_met:.3f}", f"{r.protection_deadline_met:.3f}"])
    return rows
ph = pd.read_csv(ROOT / "results/emulation/summary_by_phase.csv")
rows = []
for phase in ("normal", "failure"):
    for r in emu_rows(ph[ph.phase == phase], None):
        rows.append([{"normal": "Normal", "failure": "After failure"}[phase]] + r)
hdr = ["Delay (ms)", "P95 (ms)", "Loss", "Deadline met", "Prot. met"]
write("S7_phase", tabular(["Phase", "Method"] + hdr, rows, "llrrrrr", group_breaks=(5,)))
fb = pd.read_csv(ROOT / "results/emulation/failure_by_network.csv")
fb["_n"] = fb.network.map(NETS.index)
fb = fb.sort_values(["_n", "algorithm"])
write("S7_network", tabular(["Network", "Method"] + hdr, emu_rows(fb, "network"), "llrrrrr",
                            group_breaks=tuple(range(5, len(fb), 5))))

# S1 protocol (verbatim, infrastructure details omitted) -----------------------------------------
proto = (ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
proto = re.sub(r"## Execution\n.*?(?=\n## )", "## Execution\nTwo shards on cloud CPU instances; results pushed to "
               "version control every 10 minutes. [Provider and cost details omitted.]\n", proto, flags=re.S)
proto = re.sub(r"Compute: one RunPod.*", "[Compute details omitted.]", proto)
for a, b in [("the published study (reference bus", "the [earlier LA-EAACO] study (reference bus"),
             ("reactance-derived, as published)", "reactance-derived, [as in the earlier LA-EAACO study])"),
             ("- Published methods with their original objectives", "- [Reference] methods with their original objectives"),
             ("LA-EAACO with its published objectives", "LA-EAACO with its [original] objectives"),
             ("slowed both pods", "slowed both instances")]:
    assert a in proto, a
    proto = proto.replace(a, b)
proto = proto.replace("Both pods were replaced by\n   new pods running the fixed code", "Both instances were replaced by\n   new instances running the fixed code")
(HERE / "build").mkdir(exist_ok=True)
(HERE / "build/protocol.md").write_text(proto, encoding="utf-8")
import subprocess
subprocess.run(["pandoc", str(HERE / "build/protocol.md"), "-f", "markdown-auto_identifiers", "-t", "latex", "--shift-heading-level-by=1",
                "-o", str(TAB / "S1_protocol.tex")], check=True)
t = (TAB / "S1_protocol.tex").read_text(encoding="utf-8")
t = re.sub(r"\\subsection\{CR-EAACO blind study.*?protocol\}\n", "", t, flags=re.S)
t = t.replace("\\subsubsection", "\\paragraph")
(TAB / "S1_protocol.tex").write_text(t, encoding="utf-8")

def relabel(src, dst):
    """Copy a CSV, naming runs under the original objectives as in the article."""
    dst.write_text(src.read_text(encoding="utf-8").replace("(published objectives)", "(original objectives)"),
                   encoding="utf-8")


# Data archive ------------------------------------------------------------------------------------
ARC = HERE / "build/CR-EAACO_supplementary_data"
if ARC.exists():
    shutil.rmtree(ARC)
(ARC / "aggregated").mkdir(parents=True)
for src, dst in [("results/blind/cr_runs.csv", "blind_cr_runs.csv"),
                 ("results/blind/published_runs.csv", "blind_original_objective_runs.csv"),
                 ("results/blind/ilp.csv", "ilp_references.csv"),
                 ("results/posthoc/posthoc_runs.csv", "posthoc_runs.csv"),
                 ("results/posthoc/la_eaaco_rescored.csv", "posthoc_la_eaaco_rescored.csv"),
                 ("results/emulation/emulation_runs.csv", "ns3_runs.csv")]:
    relabel(ROOT / src, ARC / dst)
for f in sorted(BA.glob("*.csv")) + sorted(EV.glob("*.csv")):
    if f.name == "ilp_gap_runs.csv":                     # derivable from the run files
        continue
    relabel(f, ARC / "aggregated" / f.name.replace("published_pooled", "original_objectives_pooled"))
shutil.copy(HERE / "build/protocol.md", ARC / "PROTOCOL.md")
shutil.copy(HERE / "DATA_README.md", ARC / "README.md")
zp = HERE / "build/CR-EAACO_supplementary_data.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(ARC.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(ARC.parent))
print("tables:", len(list(TAB.glob("*.tex"))), "| archive:", zp, f"{zp.stat().st_size / 1e6:.1f} MB")
