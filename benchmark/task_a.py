"""Task A: sim-to-real correction of hourly volumes (baselines and analyses).

Reads data/station_hours.csv and data/regions.csv (from collect_runs.py).

Splits
  A1  seen regions, unseen sites: 5 folds; sites within BLOCK_KM of each other
      (same region) form one spatial block, and a block stays in one fold.
  A2  leave one region out: train on all other regions, test on one.

Baselines
  (1) raw simulation   (2) one global scale factor
  (3) scale factor per road class x time block
  (4) gradient-boosted trees on the road, hour and region inputs (no
      simulated volume)
  (5) gradient-boosted trees on the simulation, road, hour and region inputs
  (6) MLP on the simulation, road and hour inputs. Region
      descriptors are left out: with N-1 training regions they take only N-1
      values, and an MLP extrapolates badly outside them.
  (7) gradient-boosted trees, the inputs of (5) plus network context from the link
      files (data/links/<region>.parquet, from extract_links.py):
      capacity, free speed and lanes of the count link, the simulated volume
      entering and leaving it in the same hour, and its distance to the edge
      of the region's network.

Usage
  python task_a.py            fit everything (about 30-60 min on a laptop), then report
  python task_a.py --report   rebuild table and macros from the saved CSVs

Outputs
  data/task_a_results.csv, data/task_a_transfer.csv, data/task_a_curve.csv,
  data/task_a_ablation.csv, tables/tab_task_a.tex, tables/numbers_task_a.tex

Needs: pandas, numpy, matplotlib, scikit-learn, lightgbm.
"""
import itertools
import math

import lightgbm as lgb
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from common import DATA_DIR, FIG_DIR, SHORT_NAMES, TABLE_DIR, TIME_BLOCKS

SEEDS = [0, 1, 2, 3, 4]
MIN_CELL_ROWS = 48   # rows a class x block cell needs for its own scale factor
BLOCK_KM = 2.0
N_FOLDS = 5
CURVE_SUBSETS = 10

SIM_FEATS = ["log_sim", "log_sim_opp", "sim_share_of_site"]
ROAD_FEATS = ["fclass", "urban", "num_lanes"]
TIME_FEATS = ["hour"]
# The demand level K is not an input: it is set with the count total of the
# region, so in A2 it would carry information from the held-out counts.
REGION_FEATS = ["log_residents", "transit_per_million"]
NET_FEATS = ["log_capacity", "freespeed", "net_lanes", "log_sim_up",
             "log_sim_down", "edge_km"]
ALL_FEATS = SIM_FEATS + ROAD_FEATS + TIME_FEATS + REGION_FEATS
ATTR_FEATS = ROAD_FEATS + TIME_FEATS + REGION_FEATS
MLP_FEATS = SIM_FEATS + ROAD_FEATS + TIME_FEATS
NETWORK_FEATS = ALL_FEATS + NET_FEATS
LINK_DIR = DATA_DIR / "links"


def network_features(sh: pd.DataFrame) -> pd.DataFrame:
    """Network context of each station-hour, from the major-road link files.
    Links outside the major network (a few minor-arterial stations) get NaN,
    which gradient-boosted trees handle."""
    from scipy.spatial import ConvexHull
    from shapely.geometry import Point, Polygon
    out = []
    for region, g in sh.groupby("region"):
        L = pd.read_parquet(LINK_DIR / f"{region}.parquet")
        hrs = [f"h{h:02d}" for h in range(24)]
        # Volume entering a node (sum over links ending there) and leaving it.
        into = L.groupby("to_node")[hrs].sum()
        outof = L.groupby("from_node")[hrs].sum()
        Li = L.set_index("link")
        pts = np.r_[L[["x0", "y0"]].values, L[["x1", "y1"]].values]
        pts = pts[np.isfinite(pts).all(1)]
        hull = Polygon(pts[ConvexHull(pts).vertices]).exterior
        rows = []
        for link in g.link_id.astype(str).unique():
            if link not in Li.index:
                continue
            a = Li.loc[link]
            # Upstream: volume into the link's start node, minus the reverse
            # link's share is not removed (a U-turn is rare on major roads).
            up = into.loc[a.from_node, hrs].values if a.from_node in into.index else np.zeros(24)
            down = outof.loc[a.to_node, hrs].values if a.to_node in outof.index else np.zeros(24)
            mid = Point((a.x0 + a.x1) / 2, (a.y0 + a.y1) / 2)
            for h in range(24):
                rows.append({"region": region, "link_id": link, "hour": h,
                             "log_capacity": np.log(a.capacity), "freespeed": a.freespeed,
                             "net_lanes": a.lanes, "log_sim_up": np.log1p(up[h]),
                             "log_sim_down": np.log1p(down[h]),
                             "edge_km": hull.distance(mid) / 1000})
        out.append(pd.DataFrame(rows))
    return pd.concat(out)


# ---------------------------------------------------------------- data
def load() -> pd.DataFrame:
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    reg = pd.read_csv(DATA_DIR / "regions.csv").set_index("region")
    # Simulated volume of the other direction(s) at the same site and hour.
    site_sum = sh.groupby(["region", "station_base", "hour"]).simulated.transform("sum")
    sh["sim_opp"] = site_sum - sh.simulated
    sh["log_sim"] = np.log1p(sh.simulated)
    sh["log_sim_opp"] = np.log1p(sh.sim_opp)
    sh["sim_share_of_site"] = np.where(site_sum > 0, sh.simulated / site_sum, 0.5)
    sh["urban"] = sh.urban.astype(int)
    sh["num_lanes"] = pd.to_numeric(sh.num_lanes, errors="coerce")
    sh["log_residents"] = np.log(sh.region.map(reg.residents))
    sh["k_demand"] = sh.region.map(reg.k_work)
    sh["transit_per_million"] = sh.region.map(reg.transit_routes / reg.residents * 1e6)
    sh["block"] = sh.hour.map(lambda h: next(b for b, (lo, hi) in TIME_BLOCKS.items()
                                            if lo <= h <= hi))
    sh["spatial_block"] = spatial_blocks(sh)
    sh["link_id"] = sh.link_id.astype(str)
    sh = sh.merge(network_features(sh), on=["region", "link_id", "hour"], how="left")
    return sh.reset_index(drop=True)


def spatial_blocks(sh: pd.DataFrame) -> pd.Series:
    """Union of sites closer than BLOCK_KM (within a region)."""
    sites = sh.groupby(["region", "station_base"])[["Latitude", "Longitude"]].first()
    label = {}
    for region, g in sites.groupby(level=0):
        names = list(g.index.get_level_values(1))
        lat = np.radians(g.Latitude.values)
        lon = np.radians(g.Longitude.values)
        parent = list(range(len(names)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for i, j in itertools.combinations(range(len(names)), 2):
            a = (math.sin((lat[j] - lat[i]) / 2) ** 2 + math.cos(lat[i]) *
                 math.cos(lat[j]) * math.sin((lon[j] - lon[i]) / 2) ** 2)
            if 6371 * 2 * math.asin(math.sqrt(a)) < BLOCK_KM:
                parent[find(i)] = find(j)
        for i, n in enumerate(names):
            label[(region, n)] = f"{region}:{find(i)}"
    return pd.Series([label[(r, s)] for r, s in zip(sh.region, sh.station_base)])


def a1_folds(df: pd.DataFrame, seed: int) -> np.ndarray:
    """Assign spatial blocks to folds, region by region (all regions pooled)."""
    rng = np.random.default_rng(seed)
    fold = {}
    for _, g in df.groupby("region"):
        blocks = rng.permutation(np.asarray(sorted(g.spatial_block.unique()), dtype=object))
        for i, b in enumerate(blocks):
            fold[b] = i % N_FOLDS
    out = df.spatial_block.map(fold)
    assert out.notna().all(), "every spatial block needs a fold"
    return out.values.astype(int)


# ---------------------------------------------------------------- models
def fit_predict(name: str, tr: pd.DataFrame, te: pd.DataFrame, seed: int) -> np.ndarray:
    if name == "raw":
        return te.simulated.values.astype(float)
    if name == "global":
        f = tr.observed.sum() / max(tr.simulated.sum(), 1e-9)
        return te.simulated.values * f
    if name == "class_block":
        g = tr.groupby(["fclass", "block"]).agg(o=("observed", "sum"), s=("simulated", "sum"),
                                                 n=("observed", "size"))
        glob = tr.observed.sum() / max(tr.simulated.sum(), 1e-9)
        # A cell with little data or almost no simulated volume gets the global
        # factor; otherwise o/s can explode (simulated sum near zero).
        ok = (g.n >= MIN_CELL_ROWS) & (g.s >= 0.05 * g.o)
        fac = (g.o / g.s)[ok].to_dict()
        f = [fac.get((c, b), glob) for c, b in zip(te.fclass, te.block)]
        return te.simulated.values * np.array(f)
    feats = {"gbt_attr": ATTR_FEATS, "mlp": MLP_FEATS,
             "gbt_net": NETWORK_FEATS}.get(name, ALL_FEATS)
    X, y = tr[feats], np.log1p(tr.observed)
    if name in ("gbt_attr", "gbt_all", "gbt_net"):
        m = lgb.LGBMRegressor(n_estimators=400, learning_rate=0.05, num_leaves=31,
                              min_child_samples=20, subsample=0.8, subsample_freq=1,
                              colsample_bytree=0.9, random_state=seed, verbose=-1)
        m.fit(X, y)
    elif name == "mlp":
        m = make_pipeline(StandardScaler(), MLPRegressor(
            hidden_layer_sizes=(64, 64), alpha=1e-3, max_iter=400,
            early_stopping=True, random_state=seed))
        m.fit(X.fillna(X.median()), y)
        return to_volume(m.predict(te[feats].fillna(X.median())), y)
    else:
        raise ValueError(name)
    return to_volume(m.predict(te[feats]), y)


def to_volume(log_pred: np.ndarray, y_train: pd.Series) -> np.ndarray:
    """Back from log1p space. Predictions are clipped to the training range
    (plus a factor of 1.5), so a model cannot extrapolate to absurd volumes in
    a region whose descriptors lie outside the training regions (e.g., New
    York's population when it is held out). Applied to every learned model."""
    hi = y_train.max() + np.log(1.5)
    return np.expm1(np.clip(log_pred, 0, hi))


MODELS = {"raw": "(1) Raw simulation", "global": "(2) Global scale factor",
          "class_block": "(3) Scale per road class $\\times$ time block",
          "gbt_attr": "(4) GBT, no simulated volume",
          "gbt_all": "(5) GBT, with simulated volume",
          "mlp": "(6) MLP, with simulated volume",
          "gbt_net": "(7) GBT, with simulated volume and network"}
DETERMINISTIC = {"raw", "global", "class_block"}


def metrics(obs: np.ndarray, pred: np.ndarray) -> dict:
    err = pred - obs
    geh = np.sqrt(2 * err ** 2 / np.clip(pred + obs, 1e-9, None))
    return {"mae": np.abs(err).mean(), "rmse": np.sqrt((err ** 2).mean()),
            "geh5": 100 * (geh < 5).mean(),
            "r": np.corrcoef(obs, pred)[0, 1] if pred.std() > 0 else np.nan}


# ---------------------------------------------------------------- splits
def run_a1(df: pd.DataFrame) -> pd.DataFrame:
    out = []
    for seed in SEEDS:
        folds = a1_folds(df, seed)
        for name in MODELS:
            if name in DETERMINISTIC and seed > 0:
                continue
            pred = np.zeros(len(df))
            for f in range(N_FOLDS):
                tr, te = df[folds != f], df[folds == f]
                pred[folds == f] = fit_predict(name, tr, te, seed)
            out.append({"split": "A1", "model": name, "seed": seed,
                        **metrics(df.observed.values, pred)})
    return pd.DataFrame(out)


def run_a2(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """A2 means over held-out regions, and the result of each region."""
    out, by_region = [], []
    for seed in SEEDS:
        for name in MODELS:
            if name in DETERMINISTIC and seed > 0:
                continue
            per = []
            for region in df.region.unique():
                tr, te = df[df.region != region], df[df.region == region]
                per.append(metrics(te.observed.values, fit_predict(name, tr, te, seed)))
                by_region.append({"held_out": region, "model": name, "seed": seed, **per[-1]})
            mac = pd.DataFrame(per).mean().to_dict()   # each region weighs the same
            out.append({"split": "A2", "model": name, "seed": seed, **mac})
    return pd.DataFrame(out), pd.DataFrame(by_region)


def run_transfer(df: pd.DataFrame) -> pd.DataFrame:
    """Train on one region, test on each other region (GEH<5 share)."""
    regions = list(df.region.unique())
    rows = []
    for a in regions:
        tr = df[df.region == a]
        for b in regions:
            if a == b:
                folds = a1_folds(tr, 0)
                pred = np.zeros(len(tr))
                for f in range(N_FOLDS):
                    pred[folds == f] = fit_predict("gbt_all", tr[folds != f], tr[folds == f], 0)
                m = metrics(tr.observed.values, pred)
            else:
                te = df[df.region == b]
                m = metrics(te.observed.values, fit_predict("gbt_all", tr, te, 0))
            rows.append({"train": a, "test": b, **m})
    return pd.DataFrame(rows)


def run_curve(df: pd.DataFrame) -> pd.DataFrame:
    regions = list(df.region.unique())
    rng = np.random.default_rng(0)
    rows = []
    for held in regions:
        others = [r for r in regions if r != held]
        te = df[df.region == held]
        raw = metrics(te.observed.values, te.simulated.values)
        for k in curve_ks(len(regions)):
            n_sub = 1 if k == len(others) else CURVE_SUBSETS
            for s in range(n_sub):
                pick = list(rng.choice(others, size=k, replace=False))
                tr = df[df.region.isin(pick)]
                for name in ("gbt_all", "gbt_attr"):
                    m = metrics(te.observed.values, fit_predict(name, tr, te, s))
                    rows.append({"held_out": held, "k": k, "subset": s, "model": name,
                                 **m, "raw_geh5": raw["geh5"], "raw_mae": raw["mae"]})
    return pd.DataFrame(rows)


def run_ablation(df: pd.DataFrame) -> pd.DataFrame:
    groups = {"none": [], "simulated volume": SIM_FEATS, "road attributes": ROAD_FEATS,
              "hour": TIME_FEATS, "region descriptors": REGION_FEATS}
    rows = []
    global ALL_FEATS
    keep = list(ALL_FEATS)
    for gname, drop in groups.items():
        ALL_FEATS = [f for f in keep if f not in drop]
        # Mean over regions for each seed, then over the seeds, as in Table 3,
        # so that "none" equals (5) and "simulated volume" equals (4).
        by_seed = []
        for seed in SEEDS:
            per = []
            for region in df.region.unique():
                tr, te = df[df.region != region], df[df.region == region]
                per.append(metrics(te.observed.values, fit_predict("gbt_all", tr, te, seed)))
            by_seed.append(pd.DataFrame(per).mean())
        rows.append({"dropped": gname, **pd.DataFrame(by_seed).mean().to_dict()})
    ALL_FEATS = keep
    return pd.DataFrame(rows)


def run_mlp_diag(df: pd.DataFrame) -> pd.DataFrame:
    """A2 per region for the MLP with and without region descriptors (seed 0).
    Explains why the MLP fails on unseen regions: with N-1 training regions the
    descriptors take only N-1 values, and the MLP extrapolates outside them."""
    global ALL_FEATS
    keep = list(ALL_FEATS)
    rows = []
    for label, feats in (("all inputs", keep),
                         ("no region descriptors", [f for f in keep if f not in REGION_FEATS])):
        ALL_FEATS = feats
        for region in df.region.unique():
            tr, te = df[df.region != region], df[df.region == region]
            rows.append({"inputs": label, "region": region,
                         **metrics(te.observed.values, fit_predict("mlp", tr, te, 0))})
    ALL_FEATS = keep
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- output
def summarize(res: pd.DataFrame) -> pd.DataFrame:
    g = res.groupby(["split", "model"])[["mae", "rmse", "geh5", "r"]]
    return g.mean().join(g.std().add_suffix("_std")).reset_index()


def table(summ: pd.DataFrame) -> str:
    cols = [("A1", "mae", 0), ("A1", "geh5", 1), ("A1", "r", 2),
            ("A2", "mae", 0), ("A2", "geh5", 1), ("A2", "r", 2)]
    s = summ.set_index(["split", "model"])
    learned = [m for m in MODELS if m not in DETERMINISTIC]
    # Std bound over learned models, leaving out red cells (MAE > 2x raw).
    ok = [(sp, m) for sp in ("A1", "A2") for m in learned
          if s.loc[(sp, m), "mae"] <= 2 * s.loc[(sp, "raw"), "mae"]]
    sd_mae = s.loc[ok, "mae_std"].max()
    sd_geh = s.loc[ok, "geh5_std"].max()
    any_red = len(ok) < 2 * len(learned)
    red_txt = (", except for red values. Red: MAE more than twice that of the raw "
               "simulation. " if any_red else ". ")
    lines = [
        "% Generated by benchmark/task_a.py. Do not edit by hand.",
        "\\begin{table}[t]\\centering\\footnotesize\\setlength{\\tabcolsep}{2.8pt}",
        "\\caption{Task A results. A1 tests unseen sites in seen regions; A2 tests "
        "unseen regions (mean over held-out regions). MAE is in vehicles per hour; "
        "GEH$<$5 is the share of station-hours in percent. (1)--(3) rescale the "
        "simulated volume; (4)--(7) are learned models (Section~\\ref{sec:task-a}), "
        "with the mean over five "
        "seeds; their standard deviation is at most "
        f"{sd_mae:.0f} veh/h for MAE and {sd_geh:.1f} points for GEH$<$5{red_txt}"
        "Best in bold, second underlined.}",
        "\\label{tab:task_a}",
        "\\begin{tabular}{l rrr rrr}\\toprule",
        " & \\multicolumn{3}{c}{A1: unseen sites} & \\multicolumn{3}{c}{A2: unseen region} \\\\",
        "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}",
        "Baseline & MAE$\\downarrow$ & GEH$<$5$\\uparrow$ & $r\\uparrow$ & "
        "MAE$\\downarrow$ & GEH$<$5$\\uparrow$ & $r\\uparrow$ \\\\\\midrule"]
    # Rank on the printed (rounded) values, so ties share a mark.
    marks = {}
    for split, met, d in cols:
        v = s.loc[split][met].round(d)
        distinct = sorted(v.unique(), reverse=(met != "mae"))
        for name, x in v.items():
            marks[(split, met, name)] = ("b" if x == distinct[0] else
                                         "u" if len(distinct) > 1 and x == distinct[1] else "")
    for i, (name, label) in enumerate(SHORT_LABELS.items()):
        if i == 3:
            lines.append("\\addlinespace[2pt]")
        cells = [label]
        for split, met, d in cols:
            txt = f"{s.loc[(split, name), met]:.{d}f}"
            mk = marks[(split, met, name)]
            if met == "mae" and s.loc[(split, name), "mae"] > 2 * s.loc[(split, "raw"), "mae"]:
                cells.append(f"\\flag{{{txt}}}")   # worse than twice the raw simulation
                continue
            cells.append(f"\\textbf{{{txt}}}" if mk == "b" else
                         f"\\underline{{{txt}}}" if mk == "u" else txt)
        lines.append(" & ".join(cells) + " \\\\")
    lines += ["\\bottomrule\\end{tabular}\\end{table}", ""]
    return "\n".join(lines)


SHORT_LABELS = {"raw": "(1) Raw simulation", "global": "(2) Global factor",
                "class_block": "(3) Class $\\times$ block factor",
                "gbt_attr": "(4) GBT, no simulation",
                "gbt_all": "(5) GBT, simulation",
                "mlp": "(6) MLP, simulation",
                "gbt_net": "(7) GBT, simulation + network"}



def curve_ks(n_regions: int) -> list[int]:
    """1, 2, 4, ... below N-1, then N-1 (all other regions)."""
    ks = [k for k in (1, 2, 4, 8, 16, 32) if k < n_regions - 1]
    return ks + [n_regions - 1]


def fit_all() -> None:
    """Fit every baseline and analysis; write data/task_a_*.csv."""
    import time
    t0 = time.time()
    log = lambda msg: print(f"[{time.time() - t0:6.0f}s] {msg}", flush=True)
    df = load()
    log(f"loaded {len(df)} station-hours, {df.spatial_block.nunique()} spatial blocks")
    a1 = run_a1(df)
    log("A1 done")
    a2, a2_regions = run_a2(df)
    a2_regions.to_csv(DATA_DIR / "task_a_a2_regions.csv", index=False)
    log("A2 done")
    pd.concat([a1, a2]).to_csv(DATA_DIR / "task_a_results.csv", index=False)
    run_transfer(df).to_csv(DATA_DIR / "task_a_transfer.csv", index=False)
    log("transfer matrix done")
    run_curve(df).to_csv(DATA_DIR / "task_a_curve.csv", index=False)
    log("learning curve done")
    run_ablation(df).to_csv(DATA_DIR / "task_a_ablation.csv", index=False)
    log("ablation done")


def report() -> None:
    """Build the table and the macros from data/task_a_*.csv."""
    df = load()
    summ = summarize(pd.read_csv(DATA_DIR / "task_a_results.csv"))
    tr = pd.read_csv(DATA_DIR / "task_a_transfer.csv")
    curve = pd.read_csv(DATA_DIR / "task_a_curve.csv")
    abl = pd.read_csv(DATA_DIR / "task_a_ablation.csv").set_index("dropped")
    print(summ.round(2).to_string(index=False))
    print(abl.round(2).to_string())
    (TABLE_DIR / "tab_task_a.tex").write_text(table(summ), encoding="utf-8")

    s = summ.set_index(["split", "model"])
    c = curve.groupby(["model", "k"]).geh5.mean()
    kmax = curve.k.max()
    off = tr[tr.train != tr.test].groupby("train").geh5.mean()
    g = pd.read_csv(DATA_DIR / "task_a_a2_regions.csv").groupby(
        ["held_out", "model"]).geh5.mean().unstack()
    macros = {
        "AOneRawGEH": s.loc[("A1", "raw"), "geh5"],
        "AOneBestGEH": s.loc["A1"].geh5.max(),
        "AOneAllGEH": s.loc[("A1", "gbt_all"), "geh5"],
        "AOneAttrGEH": s.loc[("A1", "gbt_attr"), "geh5"],
        "AOneRawMAE": s.loc[("A1", "raw"), "mae"],
        "AOneAllMAE": s.loc[("A1", "gbt_all"), "mae"],
        "ATwoRawGEH": s.loc[("A2", "raw"), "geh5"],
        "ATwoGlobalGEH": s.loc[("A2", "global"), "geh5"],
        "ATwoClassGEH": s.loc[("A2", "class_block"), "geh5"],
        "ATwoAllGEH": s.loc[("A2", "gbt_all"), "geh5"],
        "ATwoAttrGEH": s.loc[("A2", "gbt_attr"), "geh5"],
        "ATwoMlpGEH": s.loc[("A2", "mlp"), "geh5"],
        "ATwoRawMAE": s.loc[("A2", "raw"), "mae"],
        "ATwoAllMAE": s.loc[("A2", "gbt_all"), "mae"],
        "ATwoAttrMAE": s.loc[("A2", "gbt_attr"), "mae"],
        "ATwoMAEGainPct": 100 * (1 - s.loc[("A2", "gbt_all"), "mae"] / s.loc[("A2", "raw"), "mae"]),
        "AblNoSimGEH": abl.loc["simulated volume", "geh5"],
        "AblNoHourGEH": abl.loc["hour", "geh5"],
        "AblNoRoadGEH": abl.loc["road attributes", "geh5"],
        "AblNoRegionGEH": abl.loc["region descriptors", "geh5"],
        "AblNoneGEH": abl.loc["none", "geh5"],
        "CurveOneGEH": c.loc[("gbt_all", 1)],
        "CurveMaxGEH": c.loc[("gbt_all", kmax)],
        "CurveMaxK": kmax,
        "TransferWorstGEH": off.min(),
        "NBlocks": df.spatial_block.nunique(),
        "AOneNetGEH": s.loc[("A1", "gbt_net"), "geh5"],
        "ATwoNetGEH": s.loc[("A2", "gbt_net"), "geh5"],
        "ATwoNetMAE": s.loc[("A2", "gbt_net"), "mae"],
        "ATwoMlpMAE": s.loc[("A2", "mlp"), "mae"],
        # Region by region (A2, mean over seeds): in how many held-out regions
        # (5) beats (4) and the raw simulation (1) on the GEH<5 share.
        "ATwoSimBeatsAttrN": (g.gbt_all > g.gbt_attr).sum(),
        "ATwoSimBeatsRawN": (g.gbt_all > g.raw).sum(),
        "ATwoNRegions": len(g),
        "CurveTwoGEH": c.loc[("gbt_all", 2)],
    }
    txt = "% Generated by benchmark/task_a.py. Do not edit by hand.\n" + "\n".join(
        f"\\newcommand{{\\{k}}}{{{v:.0f}}}" for k, v in macros.items())
    from common import REGION_NAMES
    txt += f"\n\\newcommand{{\\TransferWorstRegion}}{{{REGION_NAMES[off.idxmin()]}}}"
    txt += f"\n\\newcommand{{\\KMaxValue}}{{{df.k_demand.max():.2f}}}\n"
    (TABLE_DIR / "numbers_task_a.tex").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    import sys
    if "--report" not in sys.argv:
        fit_all()
    report()
