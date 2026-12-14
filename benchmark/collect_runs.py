"""Select the paper-campaign runs and write tidy CSV files to data/.

A run is a paper run when its core settings match CORE (sample share,
threads, heap, iterations). When a region has several matching runs, the most
recent folder is kept. Every run that was looked at is listed in
data/runs_all.csv with the reason it was kept or left out (the admission log).

Outputs
  data/runs_all.csv        every run, core settings, kept/left out + reason
  data/regions_all.csv     one row per campaign region, with the release rules
  data/regions.csv         the released regions only (statistics + quality)
  data/station_hours.csv   one row per station and daytime hour, released regions
  data/consistency.csv     simulated demand vs. the NHTS 2022 survey

All count measures use the daytime hours common.DAY_HOURS only, and are
computed here from the station-hours (not taken from the run summaries, which
use all 24 hours). A region is released when it meets every rule in common.py.
"""
import json
import math

import pandas as pd

from common import (CORE, CV_MAX, DATA_DIR, DAY_HOURS, EXAMPLES_DIR, EXCLUDE,
                    MIN_SITES, R_MIN, SIM_OBS_HI, SIM_OBS_LO, STUCK_MAX_PCT,
                    TIME_BLOCKS, fsystem_class, region_key, site_of)


def station_cv(sh: pd.DataFrame) -> float:
    """CV of the per-station sim/obs ratio of summed volumes (as the pipeline)."""
    t = sh.groupby("device_id")[["simulated", "observed"]].sum()
    r = (t.simulated / t.observed)[t.observed > 0]
    return float(r.std(ddof=0) / r.mean())


def get(obj, *keys, default=None):
    for k in keys:
        if not isinstance(obj, dict) or k not in obj:
            return default
        obj = obj[k]
    return obj


def xml_threads(folder) -> int | None:
    """Threads MATSim ran with, read from the run's config.xml."""
    import re
    f = folder / "config.xml"
    if not f.exists():
        return None
    found = re.findall(r'name="numberOfThreads"\s+value="(\d+)"',
                       f.read_text(encoding="utf-8", errors="ignore"))
    return int(found[0]) if found else None


def matching_log(folder) -> dict:
    """Station counts at each matching step, read from the run log (E14)."""
    import re
    logs = sorted(folder.glob("experiment_*.log"))
    out = {}
    if not logs:
        return out
    txt = logs[-1].read_text(encoding="utf-8", errors="ignore")
    m = re.findall(r"FHA: (\d+) stations within network area", txt)
    if m:
        out["st_in_area"] = int(m[-1])
    m = re.findall(r"FHA directional matching: (\d+) assigned, (\d+) dropped "
                   r"\((\d+) for facility-class mismatch, (\d+) by station rules "
                   r"\{'R1 part-time': (\d+), 'R4 part of roadway': (\d+), "
                   r"'R5 ramp link': (\d+)\}", txt)
    if m:
        a = [int(x) for x in m[-1]]
        out.update(st_assigned=a[0], st_dropped=a[1], st_drop_class=a[2],
                   st_drop_rules=a[3], st_drop_reversible=a[4],
                   st_drop_part=a[5], st_drop_ramp=a[6])
    return out


def core_settings(cfg: dict, folder) -> dict:
    m = cfg.get("matsim", {})
    cp = m.get("configurable_params", {})
    return {
        "scaling_factor": get(cfg, "plan_generation", "scaling_factor"),
        "threads": xml_threads(folder),
        "heap_gb": m.get("heap_size_gb"),
        "iterations": cp.get("lastIteration"),
    }


def matches_core(core: dict) -> tuple[bool, str]:
    bad = []
    for k, want in CORE.items():
        got = core.get(k)
        try:
            ok = got is not None and math.isclose(float(got), float(want))
        except (TypeError, ValueError):
            ok = False
        if not ok:
            bad.append(f"{k}={got} (need {want})")
    return (not bad, "; ".join(bad))


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    rows = []
    for folder in sorted(p for p in EXAMPLES_DIR.iterdir() if p.is_dir()):
        summ = folder / "experiment_summary.json"
        cfgf = folder / "config_used.json"
        if not (summ.exists() and cfgf.exists()):
            continue
        cfg = json.loads(cfgf.read_text(encoding="utf-8"))
        core = core_settings(cfg, folder)
        ok, why = matches_core(core)
        rows.append({"folder": folder.name, "region": region_key(folder.name),
                     **core, "core_match": ok,
                     "reason": "core settings match" if ok else why})
    runs = pd.DataFrame(rows)

    # Keep the most recent matching folder of each region.
    runs["selected"] = False
    match = runs[runs.core_match].sort_values("folder")
    latest = match.groupby("region").tail(1).index
    runs.loc[latest, "selected"] = True
    dup = runs.core_match & ~runs.selected
    runs.loc[dup, "reason"] = "older matching run of the same region"
    runs.to_csv(DATA_DIR / "runs_all.csv", index=False)

    regions, hours, cons = [], [], []
    for _, r in runs[runs.selected].iterrows():
        folder = EXAMPLES_DIR / r.folder
        s = json.loads((folder / "experiment_summary.json").read_text(encoding="utf-8"))
        cfg = json.loads((folder / "config_used.json").read_text(encoding="utf-8"))
        ev = s.get("evaluation", {})
        mo = s.get("matsim_output", {})
        k_work = get(cfg, "plan_generation", "work_scaling_multiplier")
        k_nonwork = get(cfg, "nonwork_purposes", "nonwork_trip_share")

        # Station-hours with station attributes.
        vc = pd.read_csv(folder / "evaluation" / "volume_comparison.csv")
        md = pd.read_csv(folder / "matched_devices.csv")
        md = md.rename(columns={"LOCAL_ID": "device_id"})[
            ["device_id", "f_system", "num_lanes", "Latitude", "Longitude",
             "distance_m"]]
        sh = vc.merge(md, on="device_id", how="left")
        sh.insert(0, "region", r.region)
        sh["fclass"] = sh["f_system"].map(fsystem_class)
        sh["urban"] = sh["f_system"].astype(str).str.endswith("U")
        obs_all_hours = sh.observed.sum()
        sh = sh[(sh.hour >= DAY_HOURS[0]) & (sh.hour <= DAY_HOURS[1])]
        hours.append(sh)

        daily = sh.groupby("device_id")[["observed", "simulated"]].sum()
        # The two parts of a station split over parallel roadways are one site.
        n_sites = site_of(sh["station_base"]).nunique()
        sim_obs = sh.simulated.sum() / sh.observed.sum()
        cv = station_cv(sh)
        r_hourly = sh[["simulated", "observed"]].corr().iloc[0, 1]
        stuck_pct = 100 * (mo.get("total_stuck_agents") or 0) / mo.get("output_persons_count")
        flags = []
        if not SIM_OBS_LO <= sim_obs <= SIM_OBS_HI:
            flags.append("sim/obs")
        if cv > CV_MAX:
            flags.append("cv")
        if r_hourly < R_MIN:
            flags.append("r")
        if stuck_pct > STUCK_MAX_PCT:
            flags.append("stuck")
        if n_sites < MIN_SITES:
            flags.append("sites")
        if r.region in EXCLUDE:
            flags.append("excluded: " + EXCLUDE[r.region])
        dvol = daily["observed"]
        rmse_pct = 100 * math.sqrt(((daily.simulated - dvol) ** 2).mean()) / dvol.mean()

        regions.append({
            "region": r.region, "folder": r.folder,
            "counties": len(get(cfg, "region", "counties", default=[]) or []),
            "county_fips": ";".join(get(cfg, "region", "counties", default=[]) or []),
            "residents": get(s, "population", "total_population"),
            "agents": mo.get("output_persons_count"),
            "nodes": get(s, "network", "num_nodes"),
            "links": get(s, "network", "num_links"),
            "transit_routes": get(mo, "transit", "total_routes"),
            "sites": n_sites,
            "obs_all_hours": obs_all_hours, "obs_day_hours": sh.observed.sum(),
            "stations": sh["device_id"].nunique(),
            "station_hours": len(sh),
            "k_work": k_work, "k_nonwork": k_nonwork,
            "sim_obs": sim_obs, "station_cv": cv,
            "r_hourly": r_hourly,
            "geh5_hourly_pct": 100 * (sh.geh < 5).mean(),
            "rmse_daily_pct": rmse_pct,
            **{f"ratio_{b}": (lambda d: d.simulated.sum() / d.observed.sum())(
                sh[(sh.hour >= lo) & (sh.hour <= hi)])
               for b, (lo, hi) in TIME_BLOCKS.items()},
            "stuck_agents": mo.get("total_stuck_agents"),
            # Agents that are not residents: travelers from outside and trucks
            # (one truck agent per truck trip).
            "external_agents": get(json.loads((folder / "external_summary.json").read_text(
                encoding="utf-8")), "n_agents"),
            "truck_agents": get(json.loads((folder / "freight_summary.json").read_text(
                encoding="utf-8")), "n_trips"),
            # Count series after matching: a split station adds a second part
            # ('-p2'); two stations bound to one link and direction are merged ('+').
            "st_split_parts": int(sh.device_id.astype(str).str.contains("-p").groupby(
                sh.device_id).first().sum()),
            "st_merged": int(sh.device_id.astype(str).str.contains(r"\+").groupby(
                sh.device_id).first().sum()),
            "stuck_pct": stuck_pct,
            "runtime_min": get(s, "runtime", "total_min"),
            "matsim_min": get(s, "runtime", "matsim_min"),
            "lodes_year": get(cfg, "data", "lodes", "year"),
            "count_year": get(cfg, "counts", "fha", "year"),
            **matching_log(folder),
            "admission_flags": ",".join(flags),
            "released": not flags,
        })

        nh = get(s, "demand_validation", "surveys", "nhts", default={}) or {}
        cons.append({
            "region": r.region,
            "population_compared": get(s, "demand_validation",
                                       "simulated_population", "population"),
            "trips_per_person_sim": nh.get("trips_per_person_simulated"),
            "trips_per_person_nhts": nh.get("trips_per_person_survey"),
            "trips_ratio": nh.get("trips_per_person_ratio"),
            "median_km_sim": nh.get("simulated_median_km"),
            "median_km_nhts": nh.get("survey_median_km"),
            "car_pct_sim": get(nh, "mode_share", "car", "simulated_pct"),
            "car_pct_nhts": get(nh, "mode_share", "car", "survey_pct"),
            **{f"dep_{b['block']}_sim": b.get("simulated_pct")
               for b in nh.get("departure_blocks", [])},
            **{f"dep_{b['block']}_nhts": b.get("survey_pct")
               for b in nh.get("departure_blocks", [])},
        })

    allreg = pd.DataFrame(regions).sort_values("residents").reset_index(drop=True)
    allreg.to_csv(DATA_DIR / "regions_all.csv", index=False)
    keep = set(allreg.region[allreg.released])
    reg = allreg[allreg.released].reset_index(drop=True)
    reg.to_csv(DATA_DIR / "regions.csv", index=False)
    hours = pd.concat(hours)
    hours[hours.region.isin(keep)].to_csv(DATA_DIR / "station_hours.csv", index=False)
    cons = pd.DataFrame(cons)
    cons[cons.region.isin(keep)].to_csv(DATA_DIR / "consistency.csv", index=False)

    print(f"runs looked at: {len(runs)}, selected regions: {len(reg)}")
    print(runs[["folder", "selected", "reason"]].to_string(index=False))
    print(allreg[["region", "sites", "sim_obs", "station_cv", "r_hourly",
                  "geh5_hourly_pct", "stuck_pct", "admission_flags"]]
          .round(3).to_string(index=False))
    print(f"released: {len(reg)} of {len(allreg)} regions")


if __name__ == "__main__":
    main()
