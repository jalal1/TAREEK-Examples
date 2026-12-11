# Madison, WI experiment — 2026-12-09

A Tareek run for Dane County (Madison), compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Madison keeps the knobs of its example, **1.15**. The total is **1.011** with a sample of 10% (the example at 25% gave 1.003).

The run of the same region before the campaign was the example `madison-20261201`
(25% sample, 16-CPU server). This run replaces it; the old folder is in the git history of this repository.

- **Experiment ID:** `mad_p10_k115_10iter`
- **Region:** 1 Wisconsin county — Dane (`55025`, Madison)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~16 min total (plans 6 min, MATSim 5 min, evaluation 4 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

### Paper campaign settings

These settings are the same for every region of the campaign:

| Setting | Value |
|---------|-------|
| Server | 64 vCPU, 245 GB RAM |
| Population sample | 10% (`flowCapacityFactor` 0.10, `storageCapacityFactor` 0.12, `countsScaleFactor` 10) |
| MATSim | 2026.0 with Java 25, Hermes mobsim (`hermes.endTime` 36:00:00), 10 iterations, `stuckTime` 10 s |
| Threads | 32 (MATSim global and QSim threads, plan generation processes) |
| Java heap | 160 GB for MATSim, 48 GB for the network build |
| GTFS | Mobility Database feeds, at most 365 days old |
| Random seed | 42 |
| Network and counts | built new for each run |

Per region only these can change: the two demand knobs, the counties, and the bus and
rail seeds (from the ACS commute shares).

### Against the run before the campaign

| | `madison-20261201` (before the campaign) | This run |
|---|---:|---:|
| Sample | 25% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 177,518 | 71,219 |
| Count total (sim/obs) | 1.003 | **1.011** |
| Per-station ratio CV | 0.305 | 0.293 |
| Correlation | 0.962 | 0.963 |
| Trips per person (NHTS ratio) | 0.831 | 0.83 |

The two runs differ only in the campaign settings: the sample (25% to 10%), the threads and heap, a network built again, and the GTFS feed age. The level and the spread stay almost the same, so the 10% sample is enough for Madison.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/madison-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/madison-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `madison-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.08, rail 0.01 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | Metro Transit (City of Madison) | Mobility Database |
| Shops, schools and other places | from the Wisconsin OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

16,195 agents (22.7% of all agents) cross the region boundary: 7,546 visitors, 5,678
residents who go out and come back, and 2,971 through cars. The level comes from the
HPMS car volume at the boundary stations (162,317 car crossings per weekday, against
120,343 from NextGen: ×1.35).

### Trucks

12,110 truck trips: 2,003 inbound, 2,006 outbound, 607 through and 7,494 internal.
Trucks are 22.0% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/madison-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/madison-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_events.xml.gz?download=true) | 195.8 MB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_network.xml.gz?download=true) | 3.0 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_transitSchedule.xml.gz?download=true) | 556 KB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/counts.xml?download=true) | 48 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_plans.xml.gz?download=true) | 54.3 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_persons.csv.gz?download=true) | 1.2 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_trips.csv.gz?download=true) | 5.8 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_legs.csv.gz?download=true) | 5.3 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/output_transitVehicles.xml.gz?download=true) | 5 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/madison-20261209/10.linkstats.txt.gz?download=true) | 7.6 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "madison-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/madison-20261209/config_used.json config/madison.json
python run_experiment.py --config config/madison.json
```

Before you start, change these values in the config for your machine:

| Field | Value in this run | Change to |
|-------|-------------------|-----------|
| `data.data_dir` | server path | `"../data"`, or set the `TAREEK_DATA_DIR` environment variable |
| `matsim.java_executable` | server path to Java 25 | your Java 25 (or remove it and set `TAREEK_JAVA_25`) |
| `matsim.heap_size_gb` | 160 | less than your RAM (about 60 KB per agent is needed) |
| `plan_generation.num_processes` | 32 | your CPU count, or less |

MATSim 2026.0 needs Java 25 and its library folder:
`python scripts/install_matsim.py matsim_2026`.

Output goes to `experiments/<experiment-id>/`. The large files (`network.xml`,
`plans.xml`, the MATSim `output/` folder) are **not** in this folder. The run above
makes them again from the config. The first run downloads the Wisconsin OSM extract,
the GTFS feeds and the HPMS road data.

For the setup steps, see the **[project README](https://github.com/jalal1/TAREEK#quick-start)**. The API
keys in the config are **optional** — see [Optional API keys](#optional-api-keys).

---

## Configuration

- [`config_used.json`](config_used.json) — the full Tareek config for this run
- [`config.xml`](config.xml) — the MATSim config that Tareek made
- [`counts.xml`](counts.xml) — the observed counts given to MATSim
- [`matched_devices.csv`](matched_devices.csv) — FHA count devices matched to network links
- [`demand_budget.json`](demand_budget.json) — the person-first demand budget
- [`external_summary.json`](external_summary.json) — the outside traffic: stations, level, agents
- [`freight_summary.json`](freight_summary.json) — the truck model: stations, levels, trips
- [`od_matrix_diagnostics.json`](od_matrix_diagnostics.json) — checks on the work OD matrix
- [`experiment_summary.json`](experiment_summary.json) — the full machine-readable run summary
- [`experiment_20261209_092245.log`](experiment_20261209_092245.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (1 county) | 561,335 |
| Agents simulated | 71,219 (14,760 work · 28,154 non-work · 16,195 outside · 12,110 trucks) |
| Stuck agents | 49 (0.1%) |
| Network | 36,066 nodes · 81,752 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 69.5% · ride 20.5% · school bus 6.1% · walk 1.4% · pt 2.5% |

---

## Headline results

Simulated against observed link volumes at **53 directional counts** (27 count sites,
1,272 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **1.011** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 0.956 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.293 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.963 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 48.4% | > 85% | CHECK |
| MAE / RMSE | 194 / 323 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.58 |
| Morning | 4–9 | 1.03 |
| Midday | 10–17 | 0.99 |
| Evening | 18–23 | 1.09 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 13.9 | 13.7 | 1.01 |
| Median trip length (km) | 9.0 | 6.9 | 1.30 |
| Car share (driver) | 69.8% | 64.1% | +5.7 pp |
| Ride share (passenger) | 20.5% | 23.3% | -2.8 pp |
| Transit share | 1.9% | 1.5% | +0.4 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 14 of the 53 counts are above 1.1, 19 are between 0.9 and 1.1, and 20 are below 0.9.
  The middle 80% of the counts are between 0.67 and 1.22.
- The lowest counts: `130377 dir3` (0.07), `130021 dir1` (0.48), `131959 dir1` (0.48), `131959 dir5` (0.53). The highest: `130197 dir7` (1.85), `130197 dir3` (1.53), `130008 dir3` (1.38).
- **The night is low (0.58)**, as in the other regions: the plans have few trips between midnight and 4 h.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/madison-20261209/report.html).

Data: [`evaluation/volume_comparison.csv`](evaluation/volume_comparison.csv) (per hour,
per station) · [`matsim_output/10.countscompare.txt`](matsim_output/10.countscompare.txt) (MATSim's
own count comparison) · [`matsim_output/`](matsim_output/) (mode and score statistics)

---

## MATSim count graphs

MATSim's own count graphs for iteration 10 are in [`graphs/`](graphs/). GitHub does not
show them. Download or clone the folder and open `graphs/start.html` in a browser.

---

## Per-device count reports

Observed and simulated hourly profiles for each matched count direction
(`dir` = FHA direction code, `link` = matched network link). Click a thumbnail to see
it at full size.

<table>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130001_3_linkid_71579.png"><img src="evaluation/device_reports/device_FHA_55_130001_3_linkid_71579.png" width="100%"></a><br><sub>130001 dir3 (link 71579)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130001_7_linkid_60934.png"><img src="evaluation/device_reports/device_FHA_55_130001_7_linkid_60934.png" width="100%"></a><br><sub>130001 dir7 (link 60934)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130006_1_linkid_19112.png"><img src="evaluation/device_reports/device_FHA_55_130006_1_linkid_19112.png" width="100%"></a><br><sub>130006 dir1 (link 19112)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130006_5_linkid_31519.png"><img src="evaluation/device_reports/device_FHA_55_130006_5_linkid_31519.png" width="100%"></a><br><sub>130006 dir5 (link 31519)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130008_3_linkid_20610.png"><img src="evaluation/device_reports/device_FHA_55_130008_3_linkid_20610.png" width="100%"></a><br><sub>130008 dir3 (link 20610)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130008_7_linkid_25083.png"><img src="evaluation/device_reports/device_FHA_55_130008_7_linkid_25083.png" width="100%"></a><br><sub>130008 dir7 (link 25083)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130010_3_linkid_53560.png"><img src="evaluation/device_reports/device_FHA_55_130010_3_linkid_53560.png" width="100%"></a><br><sub>130010 dir3 (link 53560)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130010_7_linkid_968.png"><img src="evaluation/device_reports/device_FHA_55_130010_7_linkid_968.png" width="100%"></a><br><sub>130010 dir7 (link 968)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130011_3_linkid_81215.png"><img src="evaluation/device_reports/device_FHA_55_130011_3_linkid_81215.png" width="100%"></a><br><sub>130011 dir3 (link 81215)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130011_7_linkid_74729.png"><img src="evaluation/device_reports/device_FHA_55_130011_7_linkid_74729.png" width="100%"></a><br><sub>130011 dir7 (link 74729)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130012_1_linkid_36270.png"><img src="evaluation/device_reports/device_FHA_55_130012_1_linkid_36270.png" width="100%"></a><br><sub>130012 dir1 (link 36270)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130012_5_linkid_36271.png"><img src="evaluation/device_reports/device_FHA_55_130012_5_linkid_36271.png" width="100%"></a><br><sub>130012 dir5 (link 36271)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130021_1_linkid_17136.png"><img src="evaluation/device_reports/device_FHA_55_130021_1_linkid_17136.png" width="100%"></a><br><sub>130021 dir1 (link 17136)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130021_5_linkid_34201.png"><img src="evaluation/device_reports/device_FHA_55_130021_5_linkid_34201.png" width="100%"></a><br><sub>130021 dir5 (link 34201)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130123_3_linkid_73642.png"><img src="evaluation/device_reports/device_FHA_55_130123_3_linkid_73642.png" width="100%"></a><br><sub>130123 dir3 (link 73642)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130123_7_linkid_78564.png"><img src="evaluation/device_reports/device_FHA_55_130123_7_linkid_78564.png" width="100%"></a><br><sub>130123 dir7 (link 78564)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130197_3_linkid_15610.png"><img src="evaluation/device_reports/device_FHA_55_130197_3_linkid_15610.png" width="100%"></a><br><sub>130197 dir3 (link 15610)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130197_7_linkid_17465.png"><img src="evaluation/device_reports/device_FHA_55_130197_7_linkid_17465.png" width="100%"></a><br><sub>130197 dir7 (link 17465)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130215_1_linkid_40760.png"><img src="evaluation/device_reports/device_FHA_55_130215_1_linkid_40760.png" width="100%"></a><br><sub>130215 dir1 (link 40760)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130215_5_linkid_31990.png"><img src="evaluation/device_reports/device_FHA_55_130215_5_linkid_31990.png" width="100%"></a><br><sub>130215 dir5 (link 31990)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130259_1_linkid_56408.png"><img src="evaluation/device_reports/device_FHA_55_130259_1_linkid_56408.png" width="100%"></a><br><sub>130259 dir1 (link 56408)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130259_5_linkid_66473.png"><img src="evaluation/device_reports/device_FHA_55_130259_5_linkid_66473.png" width="100%"></a><br><sub>130259 dir5 (link 66473)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130281_3_linkid_13449.png"><img src="evaluation/device_reports/device_FHA_55_130281_3_linkid_13449.png" width="100%"></a><br><sub>130281 dir3 (link 13449)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130281_7_linkid_46772.png"><img src="evaluation/device_reports/device_FHA_55_130281_7_linkid_46772.png" width="100%"></a><br><sub>130281 dir7 (link 46772)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130377_3_linkid_48715.png"><img src="evaluation/device_reports/device_FHA_55_130377_3_linkid_48715.png" width="100%"></a><br><sub>130377 dir3 (link 48715)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130387_3_linkid_65160.png"><img src="evaluation/device_reports/device_FHA_55_130387_3_linkid_65160.png" width="100%"></a><br><sub>130387 dir3 (link 65160)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130387_7_linkid_6996.png"><img src="evaluation/device_reports/device_FHA_55_130387_7_linkid_6996.png" width="100%"></a><br><sub>130387 dir7 (link 6996)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130427_1_linkid_11743.png"><img src="evaluation/device_reports/device_FHA_55_130427_1_linkid_11743.png" width="100%"></a><br><sub>130427 dir1 (link 11743)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130427_5_linkid_11744.png"><img src="evaluation/device_reports/device_FHA_55_130427_5_linkid_11744.png" width="100%"></a><br><sub>130427 dir5 (link 11744)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130587_3_linkid_38436.png"><img src="evaluation/device_reports/device_FHA_55_130587_3_linkid_38436.png" width="100%"></a><br><sub>130587 dir3 (link 38436)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130587_7_linkid_38956.png"><img src="evaluation/device_reports/device_FHA_55_130587_7_linkid_38956.png" width="100%"></a><br><sub>130587 dir7 (link 38956)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130604_1_linkid_31984.png"><img src="evaluation/device_reports/device_FHA_55_130604_1_linkid_31984.png" width="100%"></a><br><sub>130604 dir1 (link 31984)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_130604_5_linkid_42243.png"><img src="evaluation/device_reports/device_FHA_55_130604_5_linkid_42243.png" width="100%"></a><br><sub>130604 dir5 (link 42243)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131565_3_linkid_35663.png"><img src="evaluation/device_reports/device_FHA_55_131565_3_linkid_35663.png" width="100%"></a><br><sub>131565 dir3 (link 35663)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131565_7_linkid_23009.png"><img src="evaluation/device_reports/device_FHA_55_131565_7_linkid_23009.png" width="100%"></a><br><sub>131565 dir7 (link 23009)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131576_1_linkid_44151.png"><img src="evaluation/device_reports/device_FHA_55_131576_1_linkid_44151.png" width="100%"></a><br><sub>131576 dir1 (link 44151)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131576_5_linkid_44152.png"><img src="evaluation/device_reports/device_FHA_55_131576_5_linkid_44152.png" width="100%"></a><br><sub>131576 dir5 (link 44152)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131959_1_linkid_46429.png"><img src="evaluation/device_reports/device_FHA_55_131959_1_linkid_46429.png" width="100%"></a><br><sub>131959 dir1 (link 46429)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_131959_5_linkid_46430.png"><img src="evaluation/device_reports/device_FHA_55_131959_5_linkid_46430.png" width="100%"></a><br><sub>131959 dir5 (link 46430)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136051_3_linkid_66314.png"><img src="evaluation/device_reports/device_FHA_55_136051_3_linkid_66314.png" width="100%"></a><br><sub>136051 dir3 (link 66314)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136051_7_linkid_66313.png"><img src="evaluation/device_reports/device_FHA_55_136051_7_linkid_66313.png" width="100%"></a><br><sub>136051 dir7 (link 66313)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136053_3_linkid_39166.png"><img src="evaluation/device_reports/device_FHA_55_136053_3_linkid_39166.png" width="100%"></a><br><sub>136053 dir3 (link 39166)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136053_7_linkid_39165.png"><img src="evaluation/device_reports/device_FHA_55_136053_7_linkid_39165.png" width="100%"></a><br><sub>136053 dir7 (link 39165)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136055_1_linkid_57267.png"><img src="evaluation/device_reports/device_FHA_55_136055_1_linkid_57267.png" width="100%"></a><br><sub>136055 dir1 (link 57267)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136055_5_linkid_57387.png"><img src="evaluation/device_reports/device_FHA_55_136055_5_linkid_57387.png" width="100%"></a><br><sub>136055 dir5 (link 57387)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136056_1_linkid_22928.png"><img src="evaluation/device_reports/device_FHA_55_136056_1_linkid_22928.png" width="100%"></a><br><sub>136056 dir1 (link 22928)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136056_5_linkid_74583.png"><img src="evaluation/device_reports/device_FHA_55_136056_5_linkid_74583.png" width="100%"></a><br><sub>136056 dir5 (link 74583)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136109_1_linkid_62562.png"><img src="evaluation/device_reports/device_FHA_55_136109_1_linkid_62562.png" width="100%"></a><br><sub>136109 dir1 (link 62562)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136109_5_linkid_59976.png"><img src="evaluation/device_reports/device_FHA_55_136109_5_linkid_59976.png" width="100%"></a><br><sub>136109 dir5 (link 59976)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136113_3_linkid_42061.png"><img src="evaluation/device_reports/device_FHA_55_136113_3_linkid_42061.png" width="100%"></a><br><sub>136113 dir3 (link 42061)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136113_7_linkid_79793.png"><img src="evaluation/device_reports/device_FHA_55_136113_7_linkid_79793.png" width="100%"></a><br><sub>136113 dir7 (link 79793)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136130_1_linkid_53670.png"><img src="evaluation/device_reports/device_FHA_55_136130_1_linkid_53670.png" width="100%"></a><br><sub>136130 dir1 (link 53670)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_136130_5_linkid_61221.png"><img src="evaluation/device_reports/device_FHA_55_136130_5_linkid_61221.png" width="100%"></a><br><sub>136130 dir5 (link 61221)</sub></td>
</tr>
</table>

---

## Optional API keys

`config_used.json` refers to external services. They are **optional**. The pipeline runs
without them, with warnings and some missing data (no live ACS age split). The keys in
this config are **redacted** (`YOUR_..._KEY`). They are free:

| Field in config | Service | Register (free) |
|-----------------|---------|-----------------|
| `data.census_api_key` | U.S. Census API — ACS data | https://api.census.gov/data/key_signup.html |

The truck model and the outside traffic read the public HPMS services of the FHWA and
the NextGen NHTS OD data, which need no key.

**Never commit real keys.**

## Data credit

Map data © OpenStreetMap contributors, available under the
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/).
The road network and the results in this folder use this data. Road data: FHWA Highway
Performance Monitoring System (HPMS), public domain. Long-distance flows: NextGen NHTS
National OD data (FHWA). Transit schedules: GTFS feeds from the Mobility Database. See
[THIRD_PARTY_LICENSES.md](../THIRD_PARTY_LICENSES.md) for the other data and software.
