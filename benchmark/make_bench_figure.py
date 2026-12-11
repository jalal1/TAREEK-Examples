"""One figure for both benchmark tasks (Figure 'fig:bench' in the paper).

Reads only result files that task_a.py and task_b.py wrote, so it runs in
seconds and needs no refit:
  data/task_a_transfer.csv  (a) Task A transfer matrix
  data/task_a_curve.csv     (b) Task A learning curve
  data/task_b_b12.csv       (c) Task B setting B1, both sensor layouts
Writes figures/fig_bench.pdf and figures/fig_bench.png.
"""
from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

from common import DATA_DIR, FIG_DIR, SHORT_NAMES

mpl.rcParams.update({
    "font.family": "sans-serif", "font.size": 7, "axes.titlesize": 7,
    "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.3, "axes.linewidth": 0.6, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
})

# Okabe-Ito colors, the same as in the other figures.
BLUE, VERMILLION, GREY = "#0072B2", "#D55E00", "0.45"
B_METHODS = {"type_hour_mean": ("(1) Type-hour mean", "#999999"),
             "nearest_same_type": ("(2) Nearest sensor, same type", "#E69F00"),
             "laplacian": ("(3) Laplacian interpolation", "#009E73")}
B_LAYOUTS = {"random": ("at random", "-"), "counter": ("like real counters", "--")}

FIG_W, FIG_H = 7.0, 2.4
AX_BOTTOM, AX_TOP = 0.20, 0.77          # all three panels share these
TITLE_Y = 0.985                         # panel titles, in figure coordinates


def panel_title(fig, ax, text: str) -> None:
    x0 = ax.get_position().x0
    fig.text(x0 - 0.045, TITLE_Y, text, ha="left", va="top", fontsize=7, fontweight="bold")


def transfer_panel(fig, ax, tr: pd.DataFrame, order: list[str]) -> None:
    m = tr.pivot(index="train", columns="test", values="geh5").loc[order, order]
    lo, hi = 5 * np.floor(np.nanmin(m.values) / 5), 5 * np.ceil(np.nanmax(m.values) / 5)
    im = ax.imshow(m.values, cmap="viridis", vmin=lo, vmax=hi, aspect="auto")
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m.values[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=4.8,
                    color="white" if v < (lo + hi) / 2 else "0.1")
    lab = [SHORT_NAMES.get(r, r) for r in order]
    ax.set_xticks(range(len(order)), lab, rotation=90)
    ax.set_yticks(range(len(order)), lab)
    ax.tick_params(length=0, pad=1.5)
    ax.set_xlabel("Test region", labelpad=2)
    ax.set_ylabel("Training region", labelpad=2)
    for sp in ax.spines.values():
        sp.set_visible(False)
    pos = ax.get_position()
    cax = fig.add_axes([pos.x1 + 0.006, pos.y0, 0.008, pos.height])
    cb = fig.colorbar(im, cax=cax)
    cb.outline.set_linewidth(0.4)
    cb.ax.tick_params(labelsize=6, width=0.4, length=2)
    cb.set_label("GEH$<$5 share (%)", fontsize=6.3, labelpad=2)


def curve_panel(ax, curve: pd.DataFrame) -> None:
    c = curve.groupby(["model", "k"]).agg(geh5=("geh5", "mean"), sd=("geh5", "std")).reset_index()
    raw = curve.groupby("held_out").raw_geh5.first().mean()
    ax.axhline(raw, color=GREY, ls=":", lw=1.0)
    style = {"gbt_all": (BLUE, "(5) with the simulated volume"),
             "gbt_attr": (VERMILLION, "(4) road attributes only")}
    for name, (col, _) in style.items():
        d = c[c.model == name]
        ax.fill_between(d.k, d.geh5 - d.sd, d.geh5 + d.sd, color=col, alpha=0.13, lw=0)
        ax.plot(d.k, d.geh5, color=col, marker="o", ms=3, lw=1.2)
    ax.set_xscale("log", base=2)
    ks = sorted(curve.k.unique())
    ax.set_xticks(ks, [str(k) for k in ks])
    ax.minorticks_off()
    ax.set_xlabel("Number of training regions")
    ax.set_ylabel("GEH$<$5 share, held-out region (%)")
    ax.grid(axis="y", lw=0.3, color="0.88")
    handles = [Line2D([], [], color=col, marker="o", ms=3, lw=1.2, label=lab)
               for col, lab in style.values()]
    handles.append(Line2D([], [], color=GREY, ls=":", lw=1.0, label="(1) raw simulation"))
    ax.legend(handles=handles, frameon=False, loc="lower left", bbox_to_anchor=(-0.02, 1.0),
              borderaxespad=0.2, handlelength=1.8, labelspacing=0.25)


def b1_panel(ax, b12: pd.DataFrame) -> None:
    m = b12.groupby(["layout", "method", "rho"]).mae.mean()
    for lay, (_, ls) in B_LAYOUTS.items():
        for meth, (_, col) in B_METHODS.items():
            if (lay, meth) not in m.index:
                continue
            v = m.loc[(lay, meth)]
            ax.plot(100 * v.index, v.values, color=col, ls=ls, marker="o", ms=2.6, lw=1.2,
                    mfc=col if ls == "-" else "white", mew=0.9)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
    ax.set_yticks([200, 300, 500, 1000, 1500], ["200", "300", "500", "1000", "1500"])
    ax.set_ylim(120, 1700)
    ax.minorticks_off()
    ax.set_xlabel("Links with a sensor (%)")
    ax.set_ylabel("MAE on links without a sensor (veh/h)")
    ax.grid(axis="y", lw=0.3, color="0.88")
    meth_h = [Line2D([], [], color=col, lw=1.6, label=lab) for lab, col in B_METHODS.values()]
    lay_h = [Line2D([], [], color="0.25", ls=ls, lw=1.2, marker="o", ms=2.6,
                    mfc="0.25" if ls == "-" else "white", label=f"sensors {lab}")
             for lab, ls in B_LAYOUTS.values()]
    leg = ax.legend(handles=meth_h, frameon=False, loc="lower left", bbox_to_anchor=(-0.02, 1.0),
                    borderaxespad=0.2, handlelength=1.6, labelspacing=0.25)
    ax.add_artist(leg)
    ax.legend(handles=lay_h, frameon=False, loc="lower left", borderaxespad=0.3,
              handlelength=2.4, labelspacing=0.25)


def main() -> None:
    tr = pd.read_csv(DATA_DIR / "task_a_transfer.csv")
    curve = pd.read_csv(DATA_DIR / "task_a_curve.csv")
    b12 = pd.read_csv(DATA_DIR / "task_b_b12.csv")
    reg = pd.read_csv(DATA_DIR / "regions.csv").sort_values("residents")
    order = [r for r in reg.region if r in set(tr.train)]

    fig = plt.figure(figsize=(FIG_W, FIG_H))
    h = AX_TOP - AX_BOTTOM
    hm_w = h * FIG_H / FIG_W              # square heatmap
    ax_a = fig.add_axes([0.065, AX_BOTTOM, hm_w, h])
    ax_b = fig.add_axes([0.385, AX_BOTTOM, 0.235, h])
    ax_c = fig.add_axes([0.725, AX_BOTTOM, 0.265, h])
    transfer_panel(fig, ax_a, tr, order)
    curve_panel(ax_b, curve)
    b1_panel(ax_c, b12)
    panel_title(fig, ax_a, "(a) Task A: transfer between regions")
    panel_title(fig, ax_b, "(b) Task A: more training regions")
    panel_title(fig, ax_c, "(c) Task B: sensors on few links (B1)")
    fig.savefig(FIG_DIR / "fig_bench.pdf")
    fig.savefig(FIG_DIR / "fig_bench.png", dpi=220)
    plt.close(fig)
    print("wrote", FIG_DIR / "fig_bench.pdf")


if __name__ == "__main__":
    main()
