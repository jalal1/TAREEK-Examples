"""Build the data-quality figures from data/*.csv (vector PDF).

Outputs
  figures/fig_counts.pdf   (a) region x hour sim/obs heatmap,
                           (b) daily station volumes, simulated vs. observed
"""
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import Normalize

from common import DATA_DIR, FIG_DIR, SHORT_NAMES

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


def class_group(c: float) -> str:
    if c in (1, 2):
        return "Interstate / freeway"
    if c == 3:
        return "Principal arterial"
    return "Minor arterial / collector"


def fig_counts(reg: pd.DataFrame, sh: pd.DataFrame) -> None:
    order = list(reg.sort_values("residents").region)
    hourly = (sh.groupby(["region", "hour"])[["observed", "simulated"]].sum()
              .assign(ratio=lambda d: d.simulated / d.observed)
              .ratio.unstack("hour").loc[order])

    fig = plt.figure(figsize=(7.0, 2.55))

    # (a) heatmap of sim/obs by region and hour, log scale centered on 1.
    ax = fig.add_axes([0.075, 0.17, 0.47, 0.72])
    hours = list(hourly.columns)
    vals = np.log2(hourly.values)
    norm = Normalize(vmin=-1, vmax=1)
    im = ax.imshow(vals, aspect="auto", cmap="RdBu", norm=norm,
                   interpolation="nearest")
    # Print the ratio in every cell; dark cells get white text.
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            v = hourly.values[i, j]
            ax.text(j, i, f"{v:.2f}".lstrip("0"), ha="center", va="center",
                    fontsize=4.6, color="white" if abs(np.log2(v)) > 0.6 else "0.15")
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([SHORT_NAMES.get(r, r) for r in order])
    ax.set_xticks(range(len(hours)))
    ax.set_xticklabels([f"{h}" for h in hours])
    ax.tick_params(length=0)
    ax.set_xlabel("Hour of the day (start of the hour)")
    ax.set_title("(a) Simulated / observed volume, by region and hour",
                 loc="left")
    for s in ax.spines.values():
        s.set_visible(False)
    cax = fig.add_axes([0.555, 0.17, 0.012, 0.72])
    cb = fig.colorbar(im, cax=cax)
    ticks = [0.5, 0.7, 1, 1.4, 2]
    cb.set_ticks(np.log2(ticks))
    cb.set_ticklabels([str(t) for t in ticks])
    cb.outline.set_linewidth(0.4)
    cb.ax.tick_params(length=2)
    cb.set_label("sim / obs (log scale)", labelpad=2)

    # (b) daily volume per station, simulated vs. observed.
    ax = fig.add_axes([0.705, 0.17, 0.285, 0.72])
    daily = (sh.groupby(["region", "device_id"])
             .agg(observed=("observed", "sum"), simulated=("simulated", "sum"),
                  fclass=("fclass", "first")).reset_index())
    daily["group"] = daily.fclass.map(class_group)
    daily = daily[(daily.observed > 0) & (daily.simulated > 0)]
    for g, col in CLASS_COLORS.items():
        d = daily[daily.group == g]
        ax.scatter(d.observed, d.simulated, s=5, lw=0, alpha=0.75, color=col,
                   label=f"{g} ({len(d)})")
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
    ax.set_title("(b) Volume per station, 6 AM to 10 PM", loc="left")
    ax.legend(frameon=False, loc="upper left", fontsize=6, handletextpad=0.2,
              borderaxespad=0.1, markerscale=1.6)
    fig.savefig(FIG_DIR / "fig_counts.pdf")
    fig.savefig(FIG_DIR / "fig_counts.png", dpi=200)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(exist_ok=True)
    reg = pd.read_csv(DATA_DIR / "regions.csv")
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    fig_counts(reg, sh)
    print("wrote", FIG_DIR / "fig_counts.pdf")


if __name__ == "__main__":
    main()
