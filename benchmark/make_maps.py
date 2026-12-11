"""Map figure (vector PDF).

Outputs
  figures/fig_scenario.pdf  Figure 2: one region (Madison): (a) the major road
                            network colored by simulated volume, with the count
                            sites; (b) hourly volume summed over its stations

Reads data/regions.csv, data/station_hours.csv, data/links/madison_all.parquet
(server_extract_links.py --all-links).
"""
import geopandas as gpd
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection
from matplotlib.colors import LogNorm

from common import (COUNTY_SHP, DATA_DIR, DAY_HOURS, EXAMPLES_DIR, FIG_DIR,
                    SHORT_NAMES)

mpl.rcParams.update({
    "font.family": "sans-serif", "font.size": 7, "axes.titlesize": 7,
    "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.5, "axes.linewidth": 0.6, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
})


def fig_scenario(region: str, sh: pd.DataFrame, folder: str) -> None:
    L = pd.read_parquet(DATA_DIR / "links" / f"{region}_all.parquet")
    hrs = [f"h{h:02d}" for h in range(DAY_HOURS[0], DAY_HOURS[1] + 1)]
    L["vol"] = L[hrs].sum(1)
    L = L[np.isfinite(L[["x0", "y0", "x1", "y1"]]).all(axis=1)]
    L = L.sort_values("vol")
    md = pd.read_csv(EXAMPLES_DIR / folder / "matched_devices.csv")
    st = md.drop_duplicates("station_base")

    fig = plt.figure(figsize=(3.35, 2.05))
    ax = fig.add_axes([0.0, 0.02, 0.56, 0.86])
    segs = np.stack([L[["x0", "y0"]].values, L[["x1", "y1"]].values], 1)
    vol = L.vol.clip(lower=100).values
    norm = LogNorm(vmin=300, vmax=vol.max())
    lw = 0.15 + 1.1 * (np.log10(vol) - 2) / (np.log10(vol.max()) - 2)
    lc = LineCollection(segs, cmap="magma_r", norm=norm, linewidths=lw)
    lc.set_array(vol)
    ax.add_collection(lc)
    ax.scatter(st.utm_x, st.utm_y, s=9, facecolor="none", edgecolor="#0072B2", lw=0.7,
               label=f"Count site ({len(st)})", zorder=3)
    ax.autoscale()
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.set_title("(a) Simulated volume, 6 AM to 10 PM", loc="left", pad=2)
    ax.legend(frameon=False, loc="lower left", fontsize=5.8, handletextpad=0.2,
              borderaxespad=0)
    cax = fig.add_axes([0.05, 0.10, 0.18, 0.025])
    cb = fig.colorbar(lc, cax=cax, orientation="horizontal")
    cb.set_label("veh per link", fontsize=5.5, labelpad=1)
    cb.ax.tick_params(labelsize=5, length=1.5, pad=1)
    cb.outline.set_linewidth(0.3)
    cax.set_position([0.33, 0.07, 0.2, 0.025])

    ax = fig.add_axes([0.67, 0.2, 0.31, 0.66])
    d = sh[sh.region == region].groupby("hour")[["observed", "simulated"]].sum() / 1e3
    ax.plot(d.index, d.observed, color="0.15", lw=1.1, marker="o", ms=2, label="Observed")
    ax.plot(d.index, d.simulated, color="#D55E00", lw=1.1, marker="s", ms=2, label="Simulated")
    ax.set_xticks([6, 9, 12, 15, 18, 21])
    ax.set_xlabel("Hour of the day")
    ax.set_ylabel("Volume at all stations (k veh/h)")
    ax.set_ylim(bottom=0)
    ax.set_title("(b) Hourly volume", loc="left", pad=2)
    ax.legend(frameon=False, loc="lower center", fontsize=5.8, handlelength=1.4)
    ax.grid(axis="y", lw=0.3, color="0.88")
    fig.savefig(FIG_DIR / "fig_scenario.pdf", bbox_inches="tight", pad_inches=0.01)
    fig.savefig(FIG_DIR / "fig_scenario.png", dpi=250, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)


def main() -> None:
    reg = pd.read_csv(DATA_DIR / "regions.csv")
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    folder = reg.set_index("region").loc["madison", "folder"]
    fig_scenario("madison", sh, folder)
    print("wrote fig_scenario")


if __name__ == "__main__":
    main()
