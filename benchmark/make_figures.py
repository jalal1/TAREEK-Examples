"""Build the data-quality figures from data/*.csv (vector PDF).

Outputs
  figures/fig_counts.pdf   volume of every station over 6 AM to 10 PM,
                           simulated vs. observed, by road class
  figures/fig_hourly.pdf   simulated and observed volume per hour, summed over
                           the count stations, one panel per region
"""
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker  # noqa: F401  (mpl.ticker)
import pandas as pd

import common
from common import DATA_DIR, FIG_DIR

# One style for every figure in the paper.
mpl.rcParams.update({
    "font.family": "sans-serif", "font.size": 7, "axes.titlesize": 7,
    "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.5, "axes.linewidth": 0.6, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
})
# Road-class colors (Okabe-Ito, color-blind safe), used in all figures.
CLASS_COLORS = {"Interstate / freeway": "#0072B2",
                "Principal arterial": "#E69F00",
                "Minor arterial / collector": "#009E73"}
# Road-class markers: open shapes and a plus, so dense points stay visible.
CLASS_MARKERS = {"Interstate / freeway": "o",
                 "Principal arterial": "^",
                 "Minor arterial / collector": "+"}


def class_group(c: float) -> str:
    if c in (1, 2):
        return "Interstate / freeway"
    if c == 3:
        return "Principal arterial"
    return "Minor arterial / collector"


def fig_counts(reg: pd.DataFrame, sh: pd.DataFrame) -> None:
    """Volume of every station over 6 AM to 10 PM, simulated vs. observed,
    colored by road class (one column wide)."""
    fig = plt.figure(figsize=(3.33, 2.45))
    ax = fig.add_axes([0.17, 0.15, 0.8, 0.82])
    daily = (sh.groupby(["region", "device_id"])
             .agg(observed=("observed", "sum"), simulated=("simulated", "sum"),
                  fclass=("fclass", "first")).reset_index())
    daily["group"] = daily.fclass.map(class_group)
    daily = daily[(daily.observed > 0) & (daily.simulated > 0)]
    for g, col in CLASS_COLORS.items():
        d = daily[daily.group == g]
        m = CLASS_MARKERS[g]
        style = (dict(color=col, lw=0.6) if m == "+" else
                 dict(facecolor="none", edgecolor=col, lw=0.5))
        ax.scatter(d.observed, d.simulated, s=9, marker=m, alpha=0.85,
                   label=f"{g} ({len(d)})", **style)
    lim = [2e2, 2e5]
    ax.plot(lim, lim, color="0.2", lw=0.7)
    for f in (0.5, 2):
        ax.plot(lim, [lim[0] * f, lim[1] * f], color="0.5", lw=0.5, ls="--")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_xlabel("Observed volume, 6 AM to 10 PM (veh)")
    ax.set_ylabel("Simulated volume, 6 AM to 10 PM (veh)")
    ax.legend(frameon=False, loc="upper left", fontsize=6, handletextpad=0.2,
              borderaxespad=0.1, markerscale=1.3)
    fig.savefig(FIG_DIR / "fig_counts.pdf")
    fig.savefig(FIG_DIR / "fig_counts.png", dpi=200)
    plt.close(fig)


# The names of the tables (common.REGION_NAMES), with a real en dash.
REGION_NAMES = {k: v.replace("--", "\u2013") for k, v in common.REGION_NAMES.items()}


def fig_hourly(reg: pd.DataFrame, sh: pd.DataFrame) -> None:
    """One panel per region (2 x 5, by population): observed and simulated
    volume per hour, summed over the region's count stations."""
    reg = reg.sort_values("residents")
    agg = sh.groupby(["region", "hour"])[["observed", "simulated"]].sum() / 1e3
    fig, axes = plt.subplots(2, 5, figsize=(7.0, 2.25), sharex=True)
    for ax, (_, row) in zip(axes.flat, reg.iterrows()):
        d = agg.loc[row.region]
        ax.plot(d.index, d.observed, color="0.15", lw=1.0, marker="o", ms=1.6,
                label="Observed")
        ax.plot(d.index, d.simulated, color="#D55E00", lw=1.0, marker="s", ms=1.6,
                label="Simulated")
        ax.set_title(REGION_NAMES.get(row.region, row.region), loc="left", pad=2)
        ax.text(0.03, 0.05, f"sim/obs {row.sim_obs:.2f}\n{int(row.stations)} stations",
                transform=ax.transAxes, fontsize=5.6, color="0.35", va="bottom")
        ax.set_ylim(bottom=0)
        # At least three labeled ticks, so each panel can be read on its own.
        ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(nbins=3, min_n_ticks=3))
        ax.set_xticks([6, 12, 18])
        ax.grid(axis="y", lw=0.3, color="0.88")
        ax.tick_params(length=2, pad=1.5)
    for ax in axes[1]:
        ax.set_xlabel("Hour of the day", labelpad=1)
    for ax in axes[:, 0]:
        ax.set_ylabel("k veh/h", labelpad=2)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="upper center", ncol=2,
               fontsize=6.5, handlelength=1.6, bbox_to_anchor=(0.5, 1.0),
               borderaxespad=0.1)
    fig.subplots_adjust(left=0.06, right=0.995, bottom=0.14, top=0.86,
                        wspace=0.32, hspace=0.5)
    fig.savefig(FIG_DIR / "fig_hourly.pdf")
    fig.savefig(FIG_DIR / "fig_hourly.png", dpi=250)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(exist_ok=True)
    reg = pd.read_csv(DATA_DIR / "regions.csv")
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    fig_counts(reg, sh)
    print("wrote", FIG_DIR / "fig_counts.pdf")
    fig_hourly(reg, sh)
    print("wrote", FIG_DIR / "fig_hourly.pdf")


if __name__ == "__main__":
    main()
