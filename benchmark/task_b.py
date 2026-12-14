"""Task B: hourly volumes on every major road from a few sensors.

Reads data/links/<region>.parquet (from extract_links.py: the major
road links of each released run and their hourly volumes), data/regions.csv
and data/station_hours.csv (from collect_runs.py).

Graph
  One node per directed link of the major road network (OpenStreetMap
  motorway, trunk, primary, secondary and their ramps). An edge joins two
  consecutive links (the end node of one is the start node of the other),
  except a U-turn onto the reverse link. Ramps carry traffic between roads,
  so they stay in the graph, but they are never sensors and never scored.

Ground truth and scoring
  The simulated volume of every link in the hours DAY_HOURS (6 AM to 10 PM).
  Scored: non-sensor, non-ramp link-hours with a true volume of at least
  MIN_VOL veh/h (lower volumes are mostly sampling noise at a 10% sample).

Settings
  B-sim  the simulation stands in for reality: the sensors and the
      reference are the simulated volumes of the target region.
  B-real  real counts: in each region, hold out one real count site at a
      time; the inputs are the real counts at the other sites (and, for the
      simulation-based methods, the region's simulated volumes); the score is
      on the held-out site's real counts.

Sensor layouts (B-sim): a share RHO of the scorable links, placed
  random      uniformly at random;
  counter     at random within road types, with the road-type mix of the
              region's real count stations.

Methods
  (1) type-hour mean: mean sensor volume of the link's road type and hour;
  (2) nearest sensor on a road of the same type, by network distance;
  (3) graph Laplacian (harmonic) interpolation of the sensor volumes.
  B-real adds (4) the raw simulation, (5) the simulation times one factor
  fitted at the other sites, and (6) the simulation times a local ratio:
  the ratio observed/simulated at the other sites, interpolated over the
  graph (in logs) to the held-out site.

Usage
  python task_b.py                    run every target region in turn, then report
  python task_b.py --target=madison   run one target region (writes data/task_b_parts/)
  python task_b.py --merge            join the parts, then report
  python task_b.py --report           rebuild table and macros from data/task_b_*.csv
Several --target runs can run in parallel, then --merge joins them.
"""
import sys
import time

import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.sparse.linalg import splu

from common import DATA_DIR, DAY_HOURS, TABLE_DIR, site_of

LINK_DIR = DATA_DIR / "links"
HOURS = list(range(DAY_HOURS[0], DAY_HOURS[1] + 1))
HCOLS = [f"h{h:02d}" for h in HOURS]
TYPES = ["motorway", "trunk", "primary", "secondary"]
MIN_VOL = 100.0
RHOS = [0.005, 0.01, 0.02, 0.05, 0.10]
LAYOUTS = ["random", "counter"]
SEEDS = [0, 1, 2]

T0 = time.time()


def log(msg: str) -> None:
    print(f"[{time.time() - T0:7.0f}s] {msg}", flush=True)


# ---------------------------------------------------------------- graph
class Region:
    """The major-road graph of one region, its volumes and its real stations."""

    def __init__(self, name: str, stations: pd.DataFrame):
        L = pd.read_parquet(LINK_DIR / f"{name}.parquet").reset_index(drop=True)
        self.name = name
        self.n = len(L)
        self.link = L.link.astype(str).values
        hw = L.highway.astype(str)
        self.ramp = hw.str.endswith("_link").values
        self.type = hw.str.replace("_link", "", regex=False).map(
            {t: i for i, t in enumerate(TYPES)}).values.astype(int)
        self.Y = L[HCOLS].values.astype(np.float64)            # n x hours
        self.length = L.length.values
        # Directed edges a -> b where b starts where a ends (no U-turns).
        idx = pd.DataFrame({"i": np.arange(self.n), "fr": L.from_node.astype(str),
                            "to": L.to_node.astype(str)})
        e = idx.merge(idx, left_on="to", right_on="fr", suffixes=("_a", "_b"))
        e = e[e.to_b != e.fr_a]
        a, b = e.i_a.values, e.i_b.values
        self.A = sp.csr_matrix((np.ones(len(a)), (a, b)), shape=(self.n, self.n))
        W = ((self.A + self.A.T) > 0).astype(np.float64)
        self.lap = sp.csgraph.laplacian(W).tocsc()
        # Network distance between consecutive links: half of each length.
        Wd = sp.csr_matrix(((self.length[a] + self.length[b]) / 2, (a, b)),
                           shape=(self.n, self.n))
        self.dist = Wd.maximum(Wd.T)
        self.ncomp, self.comp = connected_components(W, directed=False)
        self.scorable = ~self.ramp
        # Real stations of this region on the major graph.
        pos = {l: i for i, l in enumerate(self.link)}
        st = stations[stations.region == name].copy()
        st["node"] = st.link_id.astype(str).map(pos)
        self.stations = st.dropna(subset=["node"]).astype({"node": int})
        mix = self.type[self.stations.node.unique()]
        self.counter_mix = np.bincount(mix, minlength=len(TYPES)) / max(len(mix), 1)

    # Sensor layouts --------------------------------------------------
    def sensors(self, rho: float, layout: str, seed: int) -> np.ndarray:
        rng = np.random.default_rng(seed)
        cand = np.flatnonzero(self.scorable & (self.Y.sum(1) > 0))
        k = max(int(round(rho * self.scorable.sum())), 4)
        if layout == "random":
            return np.sort(rng.choice(cand, size=k, replace=False))
        picks = []
        for t, share in enumerate(self.counter_mix):
            pool = cand[self.type[cand] == t]
            m = min(int(round(share * k)), len(pool))
            if m:
                picks.append(rng.choice(pool, size=m, replace=False))
        return np.sort(np.concatenate(picks))


# ---------------------------------------------------------------- methods
def type_hour_mean(R: Region, s: np.ndarray, ys: np.ndarray) -> np.ndarray:
    out = np.tile(ys.mean(0), (R.n, 1))
    for t in range(len(TYPES)):
        m = R.type[s] == t
        if m.any():
            out[R.type == t] = ys[m].mean(0)
    return out


def nearest_same_type(R: Region, s: np.ndarray, ys: np.ndarray) -> np.ndarray:
    out = type_hour_mean(R, s, ys)
    for t in range(len(TYPES)):
        m = R.type[s] == t
        if not m.any():
            continue
        _, _, src = dijkstra(R.dist, directed=False, indices=s[m], min_only=True,
                             return_predecessors=True)
        tgt = np.flatnonzero((R.type == t) & (src >= 0))
        row = {node: j for j, node in enumerate(s)}
        out[tgt] = ys[[row[x] for x in src[tgt]]]
    return out


def laplacian_interp(R: Region, s: np.ndarray, ys: np.ndarray,
                     fallback: np.ndarray | None = None) -> np.ndarray:
    """Harmonic interpolation: L_uu x_u = -L_us x_s, per connected component
    that holds a sensor; components without a sensor get the fallback."""
    out = type_hour_mean(R, s, ys) if fallback is None else fallback.copy()
    out[s] = ys
    has = np.zeros(R.ncomp, bool)
    has[R.comp[s]] = True
    u = np.flatnonzero(has[R.comp] & ~np.isin(np.arange(R.n), s))
    if len(u):
        Luu = R.lap[u][:, u].tocsc()
        Lus = R.lap[u][:, s]
        out[u] = splu(Luu).solve(-(Lus @ ys))
    return out


def score(R: Region, s: np.ndarray, pred: np.ndarray) -> dict:
    m = R.scorable.copy()
    m[s] = False
    y, p = R.Y[m], pred[m]
    keep = y >= MIN_VOL
    y, p = y[keep], p[keep]
    return {"mae": np.abs(p - y).mean(), "rmse": np.sqrt(((p - y) ** 2).mean()),
            "mape": 100 * np.mean(np.abs(p - y) / y), "n_scored": len(y)}


def run_b1(regions: dict[str, Region], targets: list[str]) -> pd.DataFrame:
    rows = []
    for name in targets:
        R = regions[name]
        for rho in RHOS:
            for layout in LAYOUTS:
                for seed in SEEDS:
                    s = R.sensors(rho, layout, seed)
                    ys = R.Y[s]
                    base = type_hour_mean(R, s, ys)
                    preds = {"type_hour_mean": base,
                             "nearest_same_type": nearest_same_type(R, s, ys),
                             "laplacian": laplacian_interp(R, s, ys, base)}
                    for method, p in preds.items():
                        rows.append({"region": name, "rho": rho, "layout": layout,
                                     "seed": seed, "method": method, "n_sensors": len(s),
                                     **score(R, s, p)})
            log(f"B-sim {name} rho={rho}")
    return pd.DataFrame(rows)


def run_b_real(regions: dict[str, Region], targets: list[str]) -> pd.DataFrame:
    """Hold out one real count site at a time."""
    rows = []
    for name in targets:
        R = regions[name]
        st = R.stations
        obs = st.pivot_table(index="device_id", columns="hour", values="observed")[HOURS]
        sim = st.pivot_table(index="device_id", columns="hour", values="simulated")[HOURS]
        node = st.drop_duplicates("device_id").set_index("device_id").node
        # Hold out a whole site: both directions, and both parts of a station
        # that is split over parallel roadways.
        site = site_of(st.drop_duplicates("device_id").set_index("device_id").station_base)
        for held in site.unique():
            te = site.index[site == held]
            tr = site.index[site != held]
            # Several stations may share a link (both directions on one
            # two-way link); average them, as a sensor reads one value.
            s_nodes, inv = np.unique(node[tr].values, return_inverse=True)
            ys = np.vstack([obs.loc[tr].values[inv == j].mean(0) for j in range(len(s_nodes))])
            base = type_hour_mean(R, s_nodes, ys)
            sim_all = R.Y
            f_glob = obs.loc[tr].values.sum() / max(sim.loc[tr].values.sum(), 1e-9)
            # Residual field: log(obs/sim) at the training stations, interpolated.
            ratio = np.log(np.maximum(ys, 1) / np.maximum(sim_all[s_nodes], 1))
            ratio_field = laplacian_interp(R, s_nodes, ratio,
                                           np.full((R.n, len(HOURS)), np.log(f_glob)))
            preds = {
                "type_hour_mean": base,
                "nearest_same_type": nearest_same_type(R, s_nodes, ys),
                "laplacian": laplacian_interp(R, s_nodes, ys, base),
                "sim_raw": sim_all,
                "sim_global": sim_all * f_glob,
                "sim_residual": sim_all * np.exp(ratio_field),
            }
            for dev in te:
                o = obs.loc[dev].values
                n_ = node[dev]
                for method, p in preds.items():
                    # Use the count's own simulated value for the raw simulation,
                    # since a station may be split over parallel links.
                    if method.startswith("sim_"):
                        scale = (sim.loc[dev].values / np.maximum(sim_all[n_], 1e-9))
                        pv = p[n_] * np.where(sim_all[n_] > 0, scale, 1)
                    else:
                        pv = p[n_]
                    for h, (oo, pp) in enumerate(zip(o, pv)):
                        rows.append({"region": name, "site": held, "device_id": dev,
                                     "hour": HOURS[h], "method": method,
                                     "observed": oo, "pred": pp})
        log(f"B-real {name}: {site.nunique()} sites")
    df = pd.DataFrame(rows)
    df["geh"] = np.sqrt(2 * (df.pred - df.observed) ** 2 / np.maximum(df.pred + df.observed, 1e-9))
    return df


# ---------------------------------------------------------------- output
LABELS = {"type_hour_mean": "(1) Type--hour mean",
          "nearest_same_type": "(2) Nearest sensor, same type",
          "laplacian": "(3) Laplacian interpolation",
          "sim_raw": "(4) Raw simulation",
          "sim_global": "(5) Simulation $\\times$ one factor",
          "sim_residual": "(6) Simulation $\\times$ local ratio"}
# Shorter labels for the Task B table, which must fit one column.
TABLE_LABELS = {"type_hour_mean": "(1) Type--hour mean",
                "nearest_same_type": "(2) Nearest, same type",
                "laplacian": "(3) Laplacian",
                "sim_raw": "(4) Raw simulation",
                "sim_global": "(5) Sim.\\ $\\times$ one factor",
                "sim_residual": "(6) Sim.\\ $\\times$ local ratio"}
TABLE_RHOS = [0.01, 0.10]
SHOW = list(LABELS)
SIM_METHODS = ["sim_raw", "sim_global", "sim_residual"]
REAL_ONLY = ["type_hour_mean", "nearest_same_type", "laplacian"]


def real_summary(br: pd.DataFrame) -> pd.DataFrame:
    per = br.groupby(["method", "region"]).apply(
        lambda d: pd.Series({"mae": (d.pred - d.observed).abs().mean(),
                             "geh5": 100 * (d.geh < 5).mean()}), include_groups=False)
    per = per.groupby("method").mean()      # each region weighs the same
    return per.loc[[m for m in SHOW if m in per.index]]


def table(b12: pd.DataFrame, br: pd.DataFrame) -> str:
    """Both settings: B-sim (MAE at TABLE_RHOS, both layouts) and B-real."""
    rs = real_summary(br)
    m = b12.groupby(["layout", "rho", "method"]).mae.mean()
    cols = [(lay, rho) for lay in LAYOUTS for rho in TABLE_RHOS]
    best_sim = {c: min(m.loc[(c[0], c[1], k)] for k in REAL_ONLY) for c in cols}
    pct = lambda r: f"{100 * r:g}\\%"
    lines = [
        "% Generated by benchmark/task_b.py. Do not edit by hand.",
        "\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{3pt}",
        "\\caption{Task B results, mean over regions; MAE in veh/h, GEH$<$5 "
        "share in \\%. B-sim: links without a sensor, mean of three sensor "
        "draws; B-real: held-out count sites. Best of each column in bold.}",
        "\\label{tab:task_b}",
        "\\begin{tabular}{l rrrr rr}\\toprule",
        " & \\multicolumn{4}{c}{B-sim: MAE} & \\multicolumn{2}{c}{B-real} \\\\",
        "\\cmidrule(lr){2-5}\\cmidrule(lr){6-7}",
        " & \\multicolumn{2}{c}{Random} & \\multicolumn{2}{c}{Counter-like} & & \\\\",
        "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
        "Method & " + " & ".join(pct(r) for _, r in cols)
        + " & MAE & GEH$<$5 \\\\\\midrule"]
    best_mae, best_geh = rs.mae.min(), rs.geh5.max()
    bold = lambda txt, on: f"\\textbf{{{txt}}}" if on else txt
    for meth, label in TABLE_LABELS.items():
        if meth == "sim_raw":
            lines.append("\\addlinespace[2pt]")
        cells = [label]
        for c in cols:
            if meth in REAL_ONLY:
                v = m.loc[(c[0], c[1], meth)]
                cells.append(bold(f"{v:.0f}", round(v) == round(best_sim[c])))
            else:
                cells.append("--")
        if meth in rs.index:
            v, g = rs.loc[meth, "mae"], rs.loc[meth, "geh5"]
            cells += [bold(f"{v:.0f}", round(v) == round(best_mae)),
                      bold(f"{g:.0f}", round(g) == round(best_geh))]
        else:
            cells += ["--", "--"]
        lines.append(" & ".join(cells) + " \\\\")
    lines += ["\\bottomrule\\end{tabular}\\end{table}", ""]
    return "\n".join(lines)


def type_mix() -> tuple[pd.Series, pd.Series]:
    """Road-type shares (%) of the real count stations on the major graph and
    of all scored major links, each a mean over regions (as Region does)."""
    sh = pd.read_csv(DATA_DIR / "station_hours.csv", usecols=["region", "device_id", "link_id"])
    sh = sh.drop_duplicates(["region", "device_id"])
    st, ln = [], []
    for name in sorted(pd.read_csv(DATA_DIR / "task_b_b12.csv").region.unique()):
        L = pd.read_parquet(LINK_DIR / f"{name}.parquet", columns=["link", "highway"])
        hw = L.highway.astype(str)
        L["t"] = hw.str.replace("_link", "", regex=False)
        ln.append(L[~hw.str.endswith("_link")].t.value_counts(normalize=True).reindex(TYPES).fillna(0))
        on = L.assign(link=L.link.astype(str)).drop_duplicates("link").set_index("link").t
        nodes = sh[sh.region == name].link_id.astype(str)
        st.append(on.reindex(nodes[nodes.isin(on.index)].unique()).value_counts(
            normalize=True).reindex(TYPES).fillna(0))
    return 100 * pd.concat(st, axis=1).mean(1), 100 * pd.concat(ln, axis=1).mean(1)


def graph_stats(regions: dict[str, Region]) -> pd.DataFrame:
    return pd.DataFrame([{"region": k, "nodes": R.n, "edges": R.A.nnz,
                          "scorable": int(R.scorable.sum()),
                          "stations_on_graph": R.stations.device_id.nunique(),
                          "link_hours_scored": int((R.Y[R.scorable] >= MIN_VOL).sum())}
                         for k, R in regions.items()])


def report() -> None:
    b12 = pd.read_csv(DATA_DIR / "task_b_b12.csv")
    br = pd.read_csv(DATA_DIR / "task_b_real.csv")
    gs = pd.read_csv(DATA_DIR / "task_b_graphs.csv")
    (TABLE_DIR / "tab_task_b.tex").write_text(table(b12, br), encoding="utf-8")
    st_mix, ln_mix = type_mix()
    m = b12.groupby(["layout", "rho", "method"]).mae.mean()
    rs = real_summary(br)
    best_real_only = rs.loc[REAL_ONLY].mae.idxmin()
    best_sim = rs.loc[SIM_METHODS].mae.idxmin()
    per = br.assign(ae=(br.pred - br.observed).abs()).groupby(["region", "method"]).ae.mean().unstack()
    sim_wins = int((per[best_sim] < per[REAL_ONLY].min(axis=1)).sum())
    lab = lambda k: LABELS[k].split(") ", 1)[1].lower().replace("$\\times$", "times")
    mac = {
        "BNodesMinK": f"{gs.nodes.min() / 1e3:.0f}",
        "BNodesMaxK": f"{gs.nodes.max() / 1e3:.0f}",
        "BNodesTotalK": f"{gs.nodes.sum() / 1e3:.0f}",
        "BLinkHoursM": f"{gs.link_hours_scored.sum() / 1e6:.1f}",
        "BMinVol": f"{MIN_VOL:.0f}",
        "BNearRandHalf": f"{m.loc[('random', 0.005, 'nearest_same_type')]:.0f}",
        "BNearRandOne": f"{m.loc[('random', 0.01, 'nearest_same_type')]:.0f}",
        "BNearRandTen": f"{m.loc[('random', 0.10, 'nearest_same_type')]:.0f}",
        "BNearCounterHalf": f"{m.loc[('counter', 0.005, 'nearest_same_type')]:.0f}",
        "BNearCounterOne": f"{m.loc[('counter', 0.01, 'nearest_same_type')]:.0f}",
        "BLapCounterOne": f"{m.loc[('counter', 0.01, 'laplacian')]:.0f}",
        "BStMotorwayPct": f"{st_mix['motorway']:.0f}",
        "BStSecondaryPct": f"{st_mix['secondary']:.0f}",
        "BLinkMotorwayPct": f"{ln_mix['motorway']:.0f}",
        "BLinkSecondaryPct": f"{ln_mix['secondary']:.0f}",
        "BNearCounterTen": f"{m.loc[('counter', 0.10, 'nearest_same_type')]:.0f}",
        "BLapRandTen": f"{m.loc[('random', 0.10, 'laplacian')]:.0f}",
        "BLapCounterTen": f"{m.loc[('counter', 0.10, 'laplacian')]:.0f}",
        "BLapCounterHalf": f"{m.loc[('counter', 0.005, 'laplacian')]:.0f}",
        "BMeanRandTen": f"{m.loc[('random', 0.10, 'type_hour_mean')]:.0f}",
        "BRealSimResMAE": f"{rs.loc['sim_residual', 'mae']:.0f}",
        "BRealSimGlobMAE": f"{rs.loc['sim_global', 'mae']:.0f}",
        "BRealSimRawMAE": f"{rs.loc['sim_raw', 'mae']:.0f}",
        "BRealSimRawGEH": f"{rs.loc['sim_raw', 'geh5']:.0f}",
        "BRealSimResGEH": f"{rs.loc['sim_residual', 'geh5']:.0f}",
        "BRealBestOnlyMAE": f"{rs.loc[best_real_only, 'mae']:.0f}",
        "BRealBestOnlyName": lab(best_real_only),
        "BRealBestOnlyGEH": f"{rs.loc[best_real_only, 'geh5']:.0f}",
        "BRealBestSimName": lab(best_sim),
        "BRealSites": f"{br.site.nunique()}",
        # Sites whose link is not on the major graph (smaller roads).
        "BRealSitesOff": f"{pd.read_csv(DATA_DIR / 'regions.csv').sites.sum() - br.site.nunique()}",
        "BRealSimWinsRegions": f"{sim_wins}",
        "BRealNRegions": f"{br.region.nunique()}",
        "BRealGainPct": f"{100 * (1 - rs.loc[best_sim, 'mae'] / rs.loc[best_real_only, 'mae']):.0f}",
    }
    txt = "% Generated by benchmark/task_b.py. Do not edit by hand.\n" + "\n".join(
        f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in mac.items()) + "\n"
    (TABLE_DIR / "numbers_task_b.tex").write_text(txt, encoding="utf-8")
    print(m.unstack("method").round(0).to_string())
    print(rs.round(1).to_string())
    print(txt)


def main() -> None:
    if "--report" in sys.argv:
        report()
        return
    parts = DATA_DIR / "task_b_parts"
    if "--merge" in sys.argv:
        pd.concat([pd.read_csv(f) for f in sorted(parts.glob("*_b12.csv"))]).to_csv(
            DATA_DIR / "task_b_b12.csv", index=False)
        pd.concat([pd.read_csv(f) for f in sorted(parts.glob("*_real.csv"))]).to_csv(
            DATA_DIR / "task_b_real.csv", index=False)
        report()
        return
    reg = pd.read_csv(DATA_DIR / "regions.csv")
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    regions = {}
    for name in reg.region:
        regions[name] = Region(name, sh)
        log(f"graph {name}: {regions[name].n} nodes, {regions[name].A.nnz} edges")
    graph_stats(regions).to_csv(DATA_DIR / "task_b_graphs.csv", index=False)
    tgt = [a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--target=")]
    targets = tgt[0].split(",") if tgt else list(regions)
    parts.mkdir(exist_ok=True)
    for name in targets:
        run_b1(regions, [name]).to_csv(parts / f"{name}_b12.csv", index=False)
        run_b_real(regions, [name]).to_csv(parts / f"{name}_real.csv", index=False)
        log(f"target {name} done")
    if not tgt:
        main_merge = [sys.argv[0], "--merge"]
        sys.argv = main_merge
        main()


if __name__ == "__main__":
    main()
