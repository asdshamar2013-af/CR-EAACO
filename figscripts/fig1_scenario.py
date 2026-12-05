"""Fig. 1: schematic of a three-class SDN smart-grid control plane under controller failure."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams.update({"font.family": "serif", "font.serif": ["TeX Gyre Termes", "Liberation Serif"], "mathtext.fontset": "stix",
                     "font.size": 7.5, "pdf.fonttype": 42})
C = {"prot": "#8c2d04", "der": "#2c6e8f", "mon": "#7a7a7a", "ctrl": "#333333"}
fig, ax = plt.subplots(figsize=(3.46, 2.45))  # 88 mm column
ax.set_xlim(0, 10); ax.set_ylim(0, 6.3); ax.axis("off")
ctrls = {"$c_1$": (1.6, 5.4), "$c_2$": (5.0, 5.4), "$c_3$": (8.4, 5.4)}
sw = [("prot", 1.0, 2.6), ("der", 2.3, 1.4), ("mon", 1.2, 0.5), ("prot", 4.3, 2.8), ("der", 5.6, 1.9),
      ("mon", 4.6, 0.6), ("mon", 6.1, 0.4), ("prot", 7.7, 2.6), ("der", 8.9, 1.5), ("mon", 7.9, 0.5)]
prim = [0, 0, 0, 1, 1, 1, 1, 2, 2, 2]
back = [1, 1, 1, 2, 0, 0, 2, 1, 1, 1]
ck = list(ctrls)
# backbone links among switches
for i, j in [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5), (5, 6), (4, 7), (7, 8), (8, 9), (0, 3), (6, 9)]:
    ax.plot([sw[i][1], sw[j][1]], [sw[i][2], sw[j][2]], color="#c8c8c8", lw=0.6, zorder=1)
for n, (k, (x, y)) in enumerate(ctrls.items()):
    failed = n == 1
    ax.add_patch(plt.Rectangle((x - 0.55, y - 0.32), 1.1, 0.64, fc="white", ec=C["ctrl"], lw=0.9,
                               ls="--" if failed else "-", zorder=3))
    ax.text(x, y, k, ha="center", va="center", zorder=4)
    if failed:
        ax.plot([x - 0.5, x + 0.5], [y - 0.28, y + 0.28], color=C["prot"], lw=1.1, zorder=5)
        ax.plot([x - 0.5, x + 0.5], [y + 0.28, y - 0.28], color=C["prot"], lw=1.1, zorder=5)
for i, (cls, x, y) in enumerate(sw):
    ax.scatter([x], [y], s=34, marker={"prot": "s", "der": "^", "mon": "o"}[cls], color=C[cls], zorder=4,
               edgecolor="white", linewidth=0.4)
    cx, cy = ctrls[ck[prim[i]]]
    ax.plot([x, cx], [y + 0.12, cy - 0.32], color=C[cls], lw=0.7, alpha=0.9, zorder=2)
    if prim[i] == 1:  # affected by failure of c2: draw backup
        bx, by = ctrls[ck[back[i]]]
        ax.add_patch(FancyArrowPatch((x, y + 0.12), (bx, by - 0.32), arrowstyle="-|>", mutation_scale=6,
                                     lw=0.7, ls=(0, (3, 2)), color=C[cls], zorder=2))
ax.annotate("no on-time\ncapacity", xy=(4.3, 2.8), xytext=(3.0, 3.75), ha="center", va="center", fontsize=6.3,
            color=C["prot"], arrowprops=dict(arrowstyle="-", lw=0.5, color=C["prot"]))
handles = [plt.Line2D([], [], marker="s", ls="", color=C["prot"], label="Protection"),
           plt.Line2D([], [], marker="^", ls="", color=C["der"], label="DER control"),
           plt.Line2D([], [], marker="o", ls="", color=C["mon"], label="Monitoring"),
           plt.Line2D([], [], color="k", lw=0.7, label="Primary"),
           plt.Line2D([], [], color="k", lw=0.7, ls=(0, (3, 2)), label="Planned backup")]
ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False,
          handlelength=1.6, columnspacing=1.0, fontsize=6.4)
fig.tight_layout(pad=0.2)
out = "manuscript/paper/figures/fig1_scenario"
fig.savefig(out + ".pdf"); fig.savefig(out + ".png", dpi=300)
