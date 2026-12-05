"""Figs. 3-7 of the evaluation, regenerated from the re-derived tables.

Run from the repository root after manuscript/evidence/rederive_sec5.py:
    python manuscript/figscripts/fig3_7_results.py
Outputs PDF (vector) and 300 dpi PNG to manuscript/paper/figures/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
TAB = ROOT / "manuscript/evidence/sec5_tables"
FIG = ROOT / "manuscript/paper/figures"
plt.rcParams.update({"font.family": "serif", "font.serif": ["TeX Gyre Termes", "Liberation Serif"],
                     "mathtext.fontset": "stix", "font.size": 7.5, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.5, "ytick.major.width": 0.5, "pdf.fonttype": 42,
                     "legend.frameon": False, "axes.spines.top": False, "axes.spines.right": False})
COL = 3.46   # 88 mm
WIDE = 7.16  # 182 mm
NAME = {"CR2-no-fswap": "CR-EAACO", "LA-EAACO": "LA-EAACO (CR model)",
        "LA-EAACO (published objectives)": "LA-EAACO", "MOEA/D": "MOEA/D", "NSGA-II": "NSGA-II",
        "SMS-EMOA": "SMS-EMOA", "SA-RF": "SA-RF", "CR2-no-prescreen": "CR-EAACO w/o pre-screening",
        "Random": "Random"}
STY = {"CR2-no-fswap": ("#8c2d04", "o", "-"), "LA-EAACO": ("#b5835a", "D", "--"),
       "LA-EAACO (published objectives)": ("#7a7a7a", "s", ":"), "MOEA/D": ("#2c6e8f", "^", "-."),
       "NSGA-II": ("#4a8f6a", "v", "--"), "SMS-EMOA": ("#6a51a3", "P", ":"), "SA-RF": ("#c98a1b", "X", "-."),
       "CR2-no-prescreen": ("#d6604d", "o", ":")}
NETS = ["case14", "case39", "case118", "case300", "Abilene", "GEANT", "HiberniaGlobal", "Deltacom", "Ion", "Chinanet"]
NLAB = {"GEANT": "GÉANT", "HiberniaGlobal": "Hibernia"}


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---- Fig. 3: per-network unserved demand and protection survival -----------
pn = pd.read_csv(TAB / "per_network.csv")
meths = ["CR2-no-fswap", "LA-EAACO", "LA-EAACO (published objectives)"]
fig, axes = plt.subplots(1, 2, figsize=(WIDE, 2.15))
w = 0.26
x = np.arange(len(NETS))
for ax, meas, lab in ((axes[0], "expected_unserved", "Expected unserved demand $f_3$"),
                      (axes[1], "protection_n1_ok", "Protection demand served after any failure")):
    for k, m in enumerate(meths):
        v = pn[pn.algorithm == m].set_index("network").loc[NETS, meas].values
        c, mk, _ = STY[m]
        ax.bar(x + (k - 1) * w, v, w, color=c, label=NAME[m], edgecolor="white", linewidth=0.3,
               hatch=["", "//", ".."][k])
    ax.set_xticks(x)
    ax.set_xticklabels([NLAB.get(n, n) for n in NETS], rotation=35, ha="right")
    ax.set_ylabel(lab)
    ax.grid(axis="y", lw=0.3, color="#dddddd"); ax.set_axisbelow(True)
axes[0].set_title("(a)", loc="left", fontsize=7.5); axes[1].set_title("(b)", loc="left", fontsize=7.5)
axes[0].legend(loc="upper right", fontsize=6.8)
fig.tight_layout(w_pad=2.0)
save(fig, "fig3_networks")

# ---- Fig. 4: median gap to the ILP optimum of f1 by K -----------------------
gk = pd.read_csv(TAB / "ilp_gap_by_K.csv").set_index("K")
fig, ax = plt.subplots(figsize=(COL, 2.1))
for m in ["CR2-no-fswap", "LA-EAACO", "MOEA/D", "NSGA-II", "SMS-EMOA", "SA-RF"]:
    c, mk, ls = STY[m]
    ax.plot(gk.index, gk[m], color=c, marker=mk, ls=ls, lw=0.9, ms=3.2, label=NAME[m])
ax.set_xlabel("Number of controllers $K$"); ax.set_ylabel("Median gap to ILP optimum of $f_1$ (%)")
ax.grid(lw=0.3, color="#dddddd"); ax.legend(ncol=2, fontsize=6.5, loc="upper left")
save(fig, "fig4_gap_by_K")

# ---- Fig. 5: anytime behaviour (budget) -------------------------------------
bud = pd.read_csv(TAB / "budget.csv")
gap = pd.read_csv(TAB / "ilp_gap_runs.csv").groupby(["budget", "algorithm"]).gap.median().reset_index()
fig, axes = plt.subplots(1, 2, figsize=(COL, 1.85))
ms5 = ["CR2-no-fswap", "CR2-no-prescreen", "LA-EAACO", "MOEA/D", "NSGA-II", "SA-RF"]
for m in ms5:
    c, mk, ls = STY[m]
    b = bud[bud.algorithm == m].sort_values("budget")
    axes[0].plot(b.budget, b.hypervolume, color=c, marker=mk, ls=ls, lw=0.9, ms=3, label=NAME[m])
    g = gap[gap.algorithm == m].sort_values("budget")
    axes[1].plot(g.budget, g.gap, color=c, marker=mk, ls=ls, lw=0.9, ms=3)
for ax in axes:
    ax.set_xticks([250, 500, 1000]); ax.set_xlabel("Evaluations"); ax.grid(lw=0.3, color="#dddddd")
axes[0].set_ylabel("Mean hypervolume"); axes[1].set_ylabel("Median gap to ILP (%)")
axes[0].set_title("(a)", loc="left", fontsize=7.5); axes[1].set_title("(b)", loc="left", fontsize=7.5)
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, fontsize=6.2,
           bbox_to_anchor=(0.5, -0.2))
fig.tight_layout(w_pad=1.2)
save(fig, "fig5_budget")

# ---- Fig. 6: ns-3 packet-level results --------------------------------------
ns = pd.read_csv(TAB / "ns3_summary.csv")
m7 = ["CR2-no-fswap", "MOEA/D", "NSGA-II", "SA-RF", "LA-EAACO (published objectives)"]
fig, axes = plt.subplots(1, 3, figsize=(WIDE, 1.95))
x = np.arange(2)
w = 0.16
for k, m in enumerate(m7):
    c, _, _ = STY[m]
    r = ns[ns.algorithm == m].set_index("phase").loc[["normal", "failure"]]
    for ax, meas in zip(axes, ["cw_delay_ms", "protection_deadline_met", "loss_rate"]):
        v = r[meas].values * (100 if meas == "loss_rate" else 1)
        ax.bar(x + (k - 2) * w, v, w, color=c, edgecolor="white", linewidth=0.3, label=NAME[m],
               hatch=["", "//", "\\\\", "..", "xx"][k])
labels = ["Weighted control delay (ms)", "Protection demand within deadline", "Message loss (%)"]
for i, (ax, lab) in enumerate(zip(axes, labels)):
    ax.set_xticks(x); ax.set_xticklabels(["Normal operation", "After single failure"])
    ax.set_ylabel(lab); ax.grid(axis="y", lw=0.3, color="#dddddd"); ax.set_axisbelow(True)
    ax.set_title(f"({'abc'[i]})", loc="left", fontsize=7.5)
axes[0].set_yscale("log")
from matplotlib.ticker import FixedLocator, ScalarFormatter, NullLocator
axes[0].yaxis.set_major_locator(FixedLocator([2, 5, 10, 20, 50, 100]))
axes[0].yaxis.set_minor_locator(NullLocator())
axes[0].yaxis.set_major_formatter(ScalarFormatter()); axes[0].set_ylim(2, 120)
fig.legend(*axes[1].get_legend_handles_labels(), loc="upper center", ncol=5, fontsize=6.8, bbox_to_anchor=(0.5, 1.08))
fig.tight_layout(w_pad=1.6)
save(fig, "fig6_ns3")
print("ok")
