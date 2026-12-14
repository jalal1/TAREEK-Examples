"""Build the LaTeX tables and the number macros from data/*.csv.

Outputs
  tables/numbers.tex          \\newcommand macros for every number in the text
  tables/tab_regions.tex      Table 2: per-region statistics and count fit
  tables/tab_consistency.tex  appendix: simulated demand vs. NHTS 2022
  tables/tab_admission.tex    appendix: every region attempted and its outcome

Values outside the agreed bars are wrapped in \\flag{...}, which prints them in
red, so they can be discussed before submission.
"""
import math

import pandas as pd

from common import (COUNTY_SHP, COUNTY_URL, CV_MAX, DATA_DIR, DAY_HOURS, K_TRIED, MIN_SITES,
                    R_MIN, REGION_NAMES, SIM_OBS_HI, SIM_OBS_LO, STUCK_MAX_PCT,
                    TABLE_DIR, TIME_BLOCKS)

SAMPLE = 0.10   # sample share of the campaign (common.CORE)


def thousands(x: float, digits: int = 0) -> str:
    s = f"{x:,.{digits}f}"
    return s.replace(",", "{,}")


def flag(text: str, bad: bool) -> str:
    return f"\\flag{{{text}}}" if bad else text


def numbers(reg: pd.DataFrame, sh: pd.DataFrame, con: pd.DataFrame) -> str:
    m = {
        "NRegions": str(len(reg)),
        "NResidentsM": f"{reg.residents.sum() / 1e6:.1f}",
        "ResidentsMinM": f"{reg.residents.min() / 1e6:.2f}",
        "ResidentsMaxM": f"{reg.residents.max() / 1e6:.1f}",
        "NAgentsM": f"{reg.agents.sum() / 1e6:.2f}",
        "NLinksM": f"{reg.links.sum() / 1e6:.2f}",
        "NSites": thousands(reg.sites.sum()),
        "NStations": thousands(reg.stations.sum()),
        "NStationHours": thousands(reg.station_hours.sum()),
        "SimObsMin": f"{reg.sim_obs.min():.2f}",
        "SimObsMax": f"{reg.sim_obs.max():.2f}",
        "RMin": f"{reg.r_hourly.min():.2f}",
        "RMax": f"{reg.r_hourly.max():.2f}",
        "GEHMin": f"{reg.geh5_hourly_pct.min():.0f}",
        "GEHMax": f"{reg.geh5_hourly_pct.max():.0f}",
        "GEHPooled": f"{100 * (sh.geh < 5).mean():.0f}",
        "DayStart": str(DAY_HOURS[0]),
        "DayEnd": str(DAY_HOURS[1] + 1),
        "DaySharePct": f"{100 * reg.obs_day_hours.sum() / reg.obs_all_hours.sum():.0f}",
        "RuleRMin": f"{R_MIN:.2f}",
        "RuleCVMax": f"{CV_MAX:.1f}",
        "RuleStuckMax": f"{STUCK_MAX_PCT:.0f}",
        "CVMin": f"{reg.station_cv.min():.2f}",
        "CVMax": f"{reg.station_cv.max():.2f}",
        "RunMinMin": f"{reg.runtime_min.min():.0f}",
        "RunMinMax": f"{reg.runtime_min.max():.0f}",
        "NTunedK": str(int((reg.k_work.round(2) != 1.15).sum())),
        "RmseDailyMin": f"{reg.rmse_daily_pct.min():.0f}",
        "RmseDailyMax": f"{reg.rmse_daily_pct.max():.0f}",
        # Sampling ceiling of hourly GEH<5 at the sample share (Poisson, scaled up).
        "GEHCeiling": f"{100 * math.erf(5 * math.sqrt(SAMPLE) / math.sqrt(2)):.0f}",
        "StuckMaxPct": f"{100 * (reg.stuck_agents / reg.agents).max():.1f}",
        "StuckMaxRegion": REGION_NAMES[reg.loc[(reg.stuck_agents / reg.agents).idxmax(), 'region']],
        "StuckMedianPct": f"{100 * (reg.stuck_agents / reg.agents).median():.1f}",
    }
    # Station matching steps, from the run logs (station = one direction).
    for col, name in [("st_in_area", "StInArea"), ("st_drop_class", "StDropClass"),
                      ("st_drop_rules", "StDropRules"), ("st_drop_reversible", "StDropRev"),
                      ("st_drop_part", "StDropPart"), ("st_drop_ramp", "StDropRamp")]:
        m[name] = thousands(reg[col].sum())
    # Stations dropped for another reason (no separate roadway for the
    # direction), stations matched, and how matching turns them into count
    # series: merged stations (two on one link and direction) and split parts.
    m["StDropOther"] = thousands((reg.st_dropped - reg.st_drop_class - reg.st_drop_rules).sum())
    m["StMatched"] = thousands(reg.st_assigned.sum())
    m["StMerged"] = thousands(reg.st_merged.sum())
    m["StSplitParts"] = thousands(reg.st_split_parts.sum())
    # Agents: residents who travel, travelers from outside, and trucks.
    res_agents = reg.agents - reg.external_agents - reg.truck_agents
    res_pct = 100 * res_agents / (SAMPLE * reg.residents)
    kdef = reg.k_work.round(2) == 1.15
    m["ResAgentPctDefMin"] = f"{res_pct[kdef].min():.0f}"
    m["ResAgentPctDefMax"] = f"{res_pct[kdef].max():.0f}"
    kmax = reg.k_work.idxmax()
    m["ResAgentPctMaxK"] = f"{res_pct[kmax]:.0f}"
    m["ResAgentMaxKRegion"] = REGION_NAMES[reg.loc[kmax, "region"]]
    ext = 100 * (reg.external_agents + reg.truck_agents) / reg.agents
    m["OutsideAgentPctMin"] = f"{ext.min():.0f}"
    m["OutsideAgentPctMax"] = f"{ext.max():.0f}"
    # Pooled sim/obs per time block (all stations, all regions).
    for block, (lo, hi) in TIME_BLOCKS.items():
        d = sh[(sh.hour >= lo) & (sh.hour <= hi)]
        m[f"Pooled{block.capitalize()}"] = f"{d.simulated.sum() / d.observed.sum():.2f}"
    # Station mix by road class.
    st = sh.drop_duplicates(["region", "device_id"])
    groups = {"Interstate": st.fclass <= 2, "Principal": st.fclass == 3, "Minor": ~(st.fclass <= 3)}  # includes one station with no class
    for name, mask in groups.items():
        m[f"NStations{name}"] = thousands(mask.sum())
    # Why the GEH<5 share is low: GEH is strict at freeway volumes.
    fw = sh.fclass <= 2
    m["GEHInterstate"] = f"{100 * (sh[fw].geh < 5).mean():.0f}"
    m["GEHOtherRoads"] = f"{100 * (sh[~fw].geh < 5).mean():.0f}"
    v_fw = sh[fw].observed.mean()
    m["MeanObsInterstate"] = thousands(100 * round(v_fw / 100))
    m["GEHTolInterstatePct"] = f"{100 * 5 * math.sqrt(v_fw) / v_fw:.0f}"
    m["ShareHoursInterstatePct"] = f"{100 * fw.mean():.0f}"
    rel = (sh.simulated - sh.observed).abs() / sh.observed
    m["MedianErrPct"] = f"{100 * rel.median():.0f}"
    m["MeanObsVol"] = thousands(sh.observed.mean())
    m["MedianErrInterstatePct"] = f"{100 * rel[fw].median():.0f}"
    # Consistency with NHTS 2022 (national; the source of the activity chains).
    m["TripsRatioMin"] = f"{con.trips_ratio.min():.2f}"
    m["TripsRatioMax"] = f"{con.trips_ratio.max():.2f}"
    m["CarSimMin"] = f"{con.car_pct_sim.min():.0f}"
    m["CarSimMax"] = f"{con.car_pct_sim.max():.0f}"
    m["CarNHTS"] = f"{con.car_pct_nhts.iloc[0]:.0f}"
    lines = ["% Generated by benchmark/make_tables.py. Do not edit by hand."]
    lines += [f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in m.items()]
    return "\n".join(lines) + "\n"


def tab_regions(reg: pd.DataFrame) -> str:
    head = (
        "% Generated by benchmark/make_tables.py. Do not edit by hand.\n"
        "\\begin{table*}[t]\n\\centering\\small\n"
        "\\caption{The regions of TAREEK-Bench, ordered by residents. "
        "Agents are the simulated persons at the 10\\% sample, including "
        "trucks and visitors from outside the region. A site is one count "
        "location; a station is one direction at a site. $K$ is the demand "
        "level. The fit columns compare simulated and observed hourly volumes "
        f"at all stations, from {DAY_HOURS[0]} AM to {DAY_HOURS[1] + 1 - 12} PM. "
        "CV is the coefficient of variation of the per-station sim/obs ratio. "
        "Run is the time to build and simulate the region.}\n"
        "\\label{tab:regions}\n"
        "\\begin{tabular}{l rrr rr c rrrr r}\n\\toprule\n"
        " & \\multicolumn{3}{c}{Size} & \\multicolumn{2}{c}{Counts} & & "
        "\\multicolumn{4}{c}{Fit to hourly counts} & \\\\\n"
        "\\cmidrule(lr){2-4}\\cmidrule(lr){5-6}\\cmidrule(lr){8-11}\n"
        "Region & Residents & Agents & Links & Sites & Stations & $K$ & "
        "sim/obs & CV & $r$ & GEH$<$5 & Run \\\\\n"
        " & (M) & (k) & (k) & & & & & & & (\\%) & (min) \\\\\n\\midrule\n")
    body = []
    for _, r in reg.iterrows():
        cells = [
            REGION_NAMES.get(r.region, r.region),
            f"{r.residents / 1e6:.2f}",
            thousands(r.agents / 1e3),
            thousands(r.links / 1e3),
            flag(str(int(r.sites)), r.sites < MIN_SITES),
            str(int(r.stations)),
            f"{r.k_work:.2f}",
            flag(f"{r.sim_obs:.2f}", not SIM_OBS_LO <= r.sim_obs <= SIM_OBS_HI),
            flag(f"{r.station_cv:.2f}", r.station_cv > CV_MAX),
            f"{r.r_hourly:.2f}",
            f"{r.geh5_hourly_pct:.0f}",
            f"{r.runtime_min:.0f}",
        ]
        body.append(" & ".join(cells) + " \\\\")
    tot = reg.sum(numeric_only=True)
    body.append("\\midrule")
    body.append(" & ".join([
        "Total", f"{tot.residents / 1e6:.1f}", thousands(tot.agents / 1e3),
        thousands(tot.links / 1e3), str(int(tot.sites)), str(int(tot.stations)),
        "", "", "", "", "", ""]) + " \\\\")
    return head + "\n".join(body) + "\n\\bottomrule\n\\end{tabular}\n\\end{table*}\n"


def tab_consistency(con: pd.DataFrame, order: list[str]) -> str:
    con = con.set_index("region").loc[order].reset_index()
    head = (
        "% Generated by benchmark/make_tables.py. Do not edit by hand.\n"
        "\\begin{table}[H]\n\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}\n"
        "\\caption{Consistency of the simulated residents with the NHTS 2022 "
        "survey that the activity chains are drawn from. Trips are counted per "
        "resident who travels. The car share is the share of trips made by car, "
        "as driver or passenger; the NHTS value is national.}\n"
        "\\label{tab:consistency}\n"
        "\\begin{tabular}{l rrr rr}\n\\toprule\n"
        " & \\multicolumn{3}{c}{Trips per traveler} & "
        "\\multicolumn{2}{c}{Car share (\\%)} \\\\\n"
        "\\cmidrule(lr){2-4}\\cmidrule(lr){5-6}\n"
        "Region & Sim. & NHTS & Ratio & Sim. & NHTS \\\\\n\\midrule\n")
    body = []
    for _, r in con.iterrows():
        body.append(" & ".join([
            REGION_NAMES.get(r.region, r.region),
            f"{r.trips_per_person_sim:.2f}", f"{r.trips_per_person_nhts:.2f}",
            flag(f"{r.trips_ratio:.2f}", not 0.9 <= r.trips_ratio <= 1.1),
            f"{r.car_pct_sim:.0f}", f"{r.car_pct_nhts:.0f}",
        ]) + " \\\\")
    return head + "\n".join(body) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n"


def county_names() -> dict[str, str]:
    """FIPS code -> 'Name, ST' from the Census county boundaries."""
    import urllib.request
    import geopandas as gpd
    if not COUNTY_SHP.exists():
        COUNTY_SHP.parent.mkdir(parents=True, exist_ok=True)
        print("downloading", COUNTY_URL)
        urllib.request.urlretrieve(COUNTY_URL, COUNTY_SHP)
    g = gpd.read_file(COUNTY_SHP, ignore_geometry=True)
    return dict(zip(g.GEOID, g.NAME + ", " + g.STUSPS))


def tab_admission(reg: pd.DataFrame) -> str:
    """Appendix: counties of every released region and the K values run."""
    names = county_names()
    rows = []
    for _, r in reg.iterrows():
        fips = str(r.county_fips).split(";")
        # Group county names by state: 'Dane (WI)'; several states joined.
        by_state: dict[str, list[str]] = {}
        for f in fips:
            name, st = names.get(f.zfill(5), f + ", ?").rsplit(", ", 1)
            by_state.setdefault(st, []).append(name)
        counties = "; ".join(f"{', '.join(v)} ({st})" for st, v in by_state.items())
        tried = K_TRIED.get(r.region, [r.k_work])
        rows.append((REGION_NAMES.get(r.region, r.region), counties,
                     ", ".join(f"{k:.2f}" for k in tried), f"{r.k_work:.2f}"))
    head = [
        "% Generated by benchmark/make_tables.py. Do not edit by hand.",
        "\\begin{table*}[t]", "\\centering\\footnotesize",
        "\\caption{Counties of each region, the demand levels $K$ run with the "
        "campaign settings, and the released one.}",
        "\\label{tab:admission}",
        "\\begin{tabular}{l p{11.8cm} l l}", "\\toprule",
        "Region & Counties & $K$ run & Released $K$ \\\\", "\\midrule"]
    body = [f"{a} & {b} & {c} & {d} \\\\" for a, b, c, d in rows]
    return "\n".join(head + body + ["\\bottomrule", "\\end{tabular}", "\\end{table*}", ""])


def main() -> None:
    TABLE_DIR.mkdir(exist_ok=True)
    reg = pd.read_csv(DATA_DIR / "regions.csv").sort_values("residents")
    sh = pd.read_csv(DATA_DIR / "station_hours.csv")
    con = pd.read_csv(DATA_DIR / "consistency.csv")
    (TABLE_DIR / "numbers.tex").write_text(numbers(reg, sh, con), encoding="utf-8")
    (TABLE_DIR / "tab_regions.tex").write_text(tab_regions(reg), encoding="utf-8")
    (TABLE_DIR / "tab_consistency.tex").write_text(
        tab_consistency(con, list(reg.region)), encoding="utf-8")
    (TABLE_DIR / "tab_admission.tex").write_text(tab_admission(reg), encoding="utf-8")
    print((TABLE_DIR / "numbers.tex").read_text())


if __name__ == "__main__":
    main()
