"""The Task A figure (Figure 'fig:bench' in the paper); one column wide.

Reads only result files that task_a.py and task_b.py wrote, so it runs in
seconds and needs no refit:
  data/task_a_transfer.csv  (a) Task A transfer matrix
  data/task_a_curve.csv     (b) Task A learning curve
The Task B results are in a table (task_b.py).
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
FIG_W, FIG_H = 3.33, 3.72               # inches; one column of the paper


def inch_axes(fig, x: float, y: float, w: float, h: float):
    """Axes placed in inches from the lower left corner of the figure."""
    return fig.add_axes([x / FIG_W, y / FIG_H, w / FIG_W, h / FIG_H])


def panel_title(fig, y: float, text: str) -> None:
    fig.text(0.02 / FIG_W, y / FIG_H, text, ha="left", va="top", fontsize=7, fontweight="bold")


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
    style = {"gbt_all": (BLUE, "(5) GBT, simulation"),
             "gbt_attr": (VERMILLION, "(4) GBT, no simulation")}
    for name, (col, _) in style.items():
        d = c[c.model == name]
        ax.fill_between(d.k, d.geh5 - d.sd, d.geh5 + d.sd, color=col, alpha=0.13, lw=0)
        ax.plot(d.k, d.geh5, color=col, marker="o", ms=3, lw=1.2)
    ks = sorted(curve.k.unique())
    ax.set_xticks(ks, [str(k) for k in ks])
    ax.minorticks_off()
    ax.set_xlabel("Number of training regions")
    ax.set_ylabel("GEH$<$5 share (%)")
    ax.grid(axis="y", lw=0.3, color="0.88")
    handles = [Line2D([], [], color=col, marker="o", ms=3, lw=1.2, label=lab)
               for col, lab in style.values()]
    handles.append(Line2D([], [], color=GREY, ls=":", lw=1.0, label="(1) Raw simulation"))
    ax.legend(handles=handles, frameon=False, loc="center left", bbox_to_anchor=(1.02, 0.5),
              borderaxespad=0.2, handlelength=1.8, labelspacing=0.5)


def main() -> None:
    tr = pd.read_csv(DATA_DIR / "task_a_transfer.csv")
    curve = pd.read_csv(DATA_DIR / "task_a_curve.csv")
    reg = pd.read_csv(DATA_DIR / "regions.csv").sort_values("residents")
    order = [r for r in reg.region if r in set(tr.train)]

    fig = plt.figure(figsize=(FIG_W, FIG_H))
    hm = 1.55                               # heatmap side, inches
    ax_a = inch_axes(fig, 0.78, 1.98, hm, hm)
    ax_b = inch_axes(fig, 0.42, 0.38, 1.55, 0.98)
    transfer_panel(fig, ax_a, tr, order)
    curve_panel(ax_b, curve)
    panel_title(fig, FIG_H - 0.01, "(a) Transfer between regions")
    panel_title(fig, 1.56, "(b) More training regions")
    fig.savefig(FIG_DIR / "fig_bench.pdf")
    fig.savefig(FIG_DIR / "fig_bench.png", dpi=220)
    plt.close(fig)
    print("wrote", FIG_DIR / "fig_bench.pdf")


if __name__ == "__main__":
    main()
