"""The Task A figure (Figure 'fig:bench' in the paper); one column wide.

Reads only result files that task_a.py wrote, so it runs in seconds and needs
no refit:
  data/task_a_a2_regions.csv  (a) A2 result of each held-out region
  data/task_a_curve.csv       (b) learning curve over the number of regions
The Task B results are in a table (task_b.py).
Writes figures/fig_bench.pdf and figures/fig_bench.png.
"""
from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D

from common import DATA_DIR, FIG_DIR, REGION_NAMES

mpl.rcParams.update({
    "font.family": "sans-serif", "font.size": 7, "axes.titlesize": 7,
    "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.3, "axes.linewidth": 0.6, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
})

# Okabe-Ito colors, the same as in the other figures.
BLUE, VERMILLION, GREY = "#0072B2", "#D55E00", "0.45"
FIG_W, FIG_H = 3.33, 3.30               # inches; one column of the paper
# Baselines shown, with their style: color, marker, filled, label.
STYLE = {
    "raw": (GREY, "o", False, "(1) Raw sim."),
    "gbt_attr": (VERMILLION, "^", True, "(4) GBT, no sim."),
    "gbt_all": (BLUE, "o", True, "(5) GBT, sim."),
}


def name(region: str) -> str:
    return REGION_NAMES.get(region, region).replace("--", "–")


def inch_axes(fig, x: float, y: float, w: float, h: float):
    """Axes placed in inches from the lower left corner of the figure."""
    return fig.add_axes([x / FIG_W, y / FIG_H, w / FIG_W, h / FIG_H])


def panel_title(fig, y: float, text: str) -> None:
    fig.text(0.02 / FIG_W, y / FIG_H, text, ha="left", va="top", fontsize=7, fontweight="bold")


def marker(ax, x, y, model: str, size: float = 3.4) -> None:
    col, mk, filled, _ = STYLE[model]
    ax.plot(x, y, ls="none", marker=mk, ms=size, mew=0.9, color=col,
            mfc=col if filled else "white", zorder=3)


def region_panel(ax, a2: pd.DataFrame, order: list[str]) -> None:
    """GEH<5 share in each held-out region (A2): one row per region."""
    m = a2.groupby(["held_out", "model"]).geh5.mean().unstack()
    for i, region in enumerate(order):
        row = m.loc[region]
        lo, hi = row[list(STYLE)].min(), row[list(STYLE)].max()
        ax.plot([lo, hi], [i, i], color="0.82", lw=0.8, zorder=1)
        for model in STYLE:
            marker(ax, row[model], i, model)
    ax.set_yticks(range(len(order)), [name(r) for r in order])
    ax.set_ylim(len(order) - 0.5, -0.5)            # smallest region on top
    ax.set_xlabel("GEH$<$5 share in the held-out region (%)", labelpad=2)
    ax.grid(axis="x", lw=0.3, color="0.88")
    ax.tick_params(axis="y", length=0, pad=2)
    handles = [Line2D([], [], ls="none", marker=mk, ms=3.4, mew=0.9, color=col,
                      mfc=col if filled else "white", label=lab)
               for col, mk, filled, lab in STYLE.values()]
    ax.legend(handles=handles, frameon=False, loc="lower right", ncol=3,
              bbox_to_anchor=(1.0, 1.0), borderaxespad=0.1, handletextpad=0.2,
              columnspacing=0.9)


def curve_panel(ax, curve: pd.DataFrame) -> None:
    c = curve.groupby(["model", "k"]).agg(geh5=("geh5", "mean"), sd=("geh5", "std")).reset_index()
    raw = curve.groupby("held_out").raw_geh5.first().mean()
    ax.axhline(raw, color=GREY, ls=":", lw=1.0)
    for model in ("gbt_attr", "gbt_all"):
        col = STYLE[model][0]
        d = c[c.model == model]
        ax.fill_between(d.k, d.geh5 - d.sd.fillna(0), d.geh5 + d.sd.fillna(0),
                        color=col, alpha=0.13, lw=0)
        ax.plot(d.k, d.geh5, color=col, lw=1.2)
        marker(ax, d.k, d.geh5, model, size=3.0)
    ks = sorted(curve.k.unique())
    ax.set_xticks(ks, [str(k) for k in ks])
    ax.minorticks_off()
    ax.set_xlabel("Number of training regions", labelpad=2)
    ax.set_ylabel("GEH$<$5 share (%)")
    ax.grid(axis="y", lw=0.3, color="0.88")
    ax.text(ks[-1], raw, "(1) raw simulation", ha="right", va="bottom",
            fontsize=5.8, color=GREY)


def main() -> None:
    a2 = pd.read_csv(DATA_DIR / "task_a_a2_regions.csv")
    curve = pd.read_csv(DATA_DIR / "task_a_curve.csv")
    reg = pd.read_csv(DATA_DIR / "regions.csv").sort_values("residents")
    order = [r for r in reg.region if r in set(a2.held_out)]

    fig = plt.figure(figsize=(FIG_W, FIG_H))
    ax_a = inch_axes(fig, 1.12, 1.76, 2.12, 1.30)
    ax_b = inch_axes(fig, 0.42, 0.33, 2.82, 0.78)
    region_panel(ax_a, a2, order)
    curve_panel(ax_b, curve)
    panel_title(fig, FIG_H - 0.01, "(a) Each unseen region (A2)")
    panel_title(fig, 1.35, "(b) More training regions")
    fig.savefig(FIG_DIR / "fig_bench.pdf")
    fig.savefig(FIG_DIR / "fig_bench.png", dpi=220)
    plt.close(fig)
    print("wrote", FIG_DIR / "fig_bench.pdf")


if __name__ == "__main__":
    main()
