# Denver, CO experiment — 2026-12-09

A Tareek run for Denver, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Denver keeps the knobs of its example, **1.15**. The total is **0.802** with a sample of 10% (the example at 15% gave 0.785). This is just at the lower end of the 0.8-1.1 range used for the examples; the trips per traveller match the survey (1.04 of NHTS, residents only), and the plans cover 75.7% of the residents against 73.2% who travel on a day in the survey.

The run of the same region before the campaign was the example `denver-20261201`
(15% sample, 16-CPU server). This run replaces it; the old folder is in the git history of this repository.

- **Experiment ID:** `den_p10_k115_10iter`
- **Region:** 5 Colorado counties — Denver (`08031`), Arapahoe (`08005`), Jefferson (`08059`), Adams (`08001`), Broomfield (`08014`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~1 h 7 min total (plans 11 min, MATSim 33 min, evaluation 13 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | `denver-20261201` (before the campaign) | This run |
|---|---:|---:|
| Sample | 15% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 443,404 | 295,576 |
| Count total (sim/obs) | 0.785 | **0.802** |
| Per-station ratio CV | 0.280 | 0.276 |
| Correlation | 0.890 | 0.898 |
| Trips per person (NHTS ratio) | 0.886 | 0.887 |

The two runs differ only in the campaign settings: the sample (15% to 10%), the threads and heap, a network built again, and the GTFS feed age. The level and the spread stay almost the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/denver-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/denver-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `denver-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.02, rail 0.01 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | RTD bus and rail, and smaller feeds | Mobility Database |
| Shops, schools and other places | from the Colorado OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

75,639 agents (25.6% of all agents) cross the region boundary: 40,270 visitors, 33,818
residents who go out and come back, and 1,551 through cars. The level comes from the
HPMS car volume at the boundary stations (769,101 car crossings per weekday, against
332,074 from NextGen: ×2.32).

### Trucks

26,996 truck trips: 3,586 inbound, 2,369 outbound, 837 through and 20,204 internal.
Trucks are 12.3% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/denver-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/denver-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_events.xml.gz?download=true) | 1.1 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_network.xml.gz?download=true) | 14.7 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_transitSchedule.xml.gz?download=true) | 1.8 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/counts.xml?download=true) | 42 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_plans.xml.gz?download=true) | 339.6 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_persons.csv.gz?download=true) | 5.4 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_trips.csv.gz?download=true) | 26.7 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_legs.csv.gz?download=true) | 24.6 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/output_transitVehicles.xml.gz?download=true) | 23 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/denver-20261209/10.linkstats.txt.gz?download=true) | 26.6 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "denver-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/denver-20261209/config_used.json config/denver.json
python run_experiment.py --config config/denver.json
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
makes them again from the config. The first run downloads the Colorado OSM extract,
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
- [`experiment_20261209_113356.log`](experiment_20261209_113356.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (5 counties) | 2,548,575 |
| Agents simulated | 295,576 (64,362 work · 128,579 non-work · 75,639 outside · 26,996 trucks) |
| Stuck agents | 553 (0.2%) |
| Network | 175,075 nodes · 394,949 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 69.6% · ride 21.3% · school bus 6.4% · walk 1.3% · pt 1.4% |

---

## Headline results

Simulated against observed link volumes at **46 directional counts** (23 count sites,
1,104 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.802** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.778 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.276 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.898 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 24.1% | > 85% | CHECK |
| MAE / RMSE | 596 / 945 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.21 |
| Morning | 4–9 | 0.78 |
| Midday | 10–17 | 0.83 |
| Evening | 18–23 | 0.83 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.92 | 2.82 | 1.03 |
| Mean trip length (km) | 13.3 | 13.7 | 0.97 |
| Median trip length (km) | 8.2 | 6.9 | 1.19 |
| Car share (driver) | 69.0% | 64.1% | +4.9 pp |
| Ride share (passenger) | 21.4% | 23.3% | -1.9 pp |
| Transit share | 1.8% | 1.5% | +0.3 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 6 of the 46 counts are above 1.1, 5 are between 0.9 and 1.1, and 35 are below 0.9.
  The middle 80% of the counts are between 0.55 and 1.11.
- The lowest counts: `503 dir7` (0.36), `511 dir3` (0.42), `511 dir7` (0.45), `103926 dir1` (0.54). The highest: `3 dir7` (1.40), `3 dir3` (1.25), `506 dir1` (1.19).
- **The level is low at all times of the day** (morning 0.78, midday 0.83, evening 0.83), not only in one block. **The night is low (0.21)**, as in all regions.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/denver-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000002_3_linkid_84390.png"><img src="evaluation/device_reports/device_FHA_08_000002_3_linkid_84390.png" width="100%"></a><br><sub>2 dir3 (link 84390)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000002_7_linkid_151171.png"><img src="evaluation/device_reports/device_FHA_08_000002_7_linkid_151171.png" width="100%"></a><br><sub>2 dir7 (link 151171)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000003_3_linkid_96302.png"><img src="evaluation/device_reports/device_FHA_08_000003_3_linkid_96302.png" width="100%"></a><br><sub>3 dir3 (link 96302)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000003_7_linkid_312714.png"><img src="evaluation/device_reports/device_FHA_08_000003_7_linkid_312714.png" width="100%"></a><br><sub>3 dir7 (link 312714)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000006_1_linkid_131048.png"><img src="evaluation/device_reports/device_FHA_08_000006_1_linkid_131048.png" width="100%"></a><br><sub>6 dir1 (link 131048)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000006_5_linkid_46600.png"><img src="evaluation/device_reports/device_FHA_08_000006_5_linkid_46600.png" width="100%"></a><br><sub>6 dir5 (link 46600)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000107_3_linkid_181839.png"><img src="evaluation/device_reports/device_FHA_08_000107_3_linkid_181839.png" width="100%"></a><br><sub>107 dir3 (link 181839)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000107_7_linkid_272034.png"><img src="evaluation/device_reports/device_FHA_08_000107_7_linkid_272034.png" width="100%"></a><br><sub>107 dir7 (link 272034)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000108_3_linkid_85308.png"><img src="evaluation/device_reports/device_FHA_08_000108_3_linkid_85308.png" width="100%"></a><br><sub>108 dir3 (link 85308)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000108_7_linkid_290331.png"><img src="evaluation/device_reports/device_FHA_08_000108_7_linkid_290331.png" width="100%"></a><br><sub>108 dir7 (link 290331)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000503_3_linkid_323494.png"><img src="evaluation/device_reports/device_FHA_08_000503_3_linkid_323494.png" width="100%"></a><br><sub>503 dir3 (link 323494)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000503_7_linkid_43058.png"><img src="evaluation/device_reports/device_FHA_08_000503_7_linkid_43058.png" width="100%"></a><br><sub>503 dir7 (link 43058)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000504_3_linkid_63879.png"><img src="evaluation/device_reports/device_FHA_08_000504_3_linkid_63879.png" width="100%"></a><br><sub>504 dir3 (link 63879)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000504_7_linkid_63880.png"><img src="evaluation/device_reports/device_FHA_08_000504_7_linkid_63880.png" width="100%"></a><br><sub>504 dir7 (link 63880)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000506_1_linkid_325856.png"><img src="evaluation/device_reports/device_FHA_08_000506_1_linkid_325856.png" width="100%"></a><br><sub>506 dir1 (link 325856)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000506_5_linkid_326426.png"><img src="evaluation/device_reports/device_FHA_08_000506_5_linkid_326426.png" width="100%"></a><br><sub>506 dir5 (link 326426)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000510_3_linkid_3902.png"><img src="evaluation/device_reports/device_FHA_08_000510_3_linkid_3902.png" width="100%"></a><br><sub>510 dir3 (link 3902)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000510_7_linkid_245206.png"><img src="evaluation/device_reports/device_FHA_08_000510_7_linkid_245206.png" width="100%"></a><br><sub>510 dir7 (link 245206)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000511_3_linkid_200209.png"><img src="evaluation/device_reports/device_FHA_08_000511_3_linkid_200209.png" width="100%"></a><br><sub>511 dir3 (link 200209)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000511_7_linkid_75950.png"><img src="evaluation/device_reports/device_FHA_08_000511_7_linkid_75950.png" width="100%"></a><br><sub>511 dir7 (link 75950)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000512_3_linkid_222011.png"><img src="evaluation/device_reports/device_FHA_08_000512_3_linkid_222011.png" width="100%"></a><br><sub>512 dir3 (link 222011)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000512_7_linkid_388835.png"><img src="evaluation/device_reports/device_FHA_08_000512_7_linkid_388835.png" width="100%"></a><br><sub>512 dir7 (link 388835)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000661_1_linkid_346581.png"><img src="evaluation/device_reports/device_FHA_08_000661_1_linkid_346581.png" width="100%"></a><br><sub>661 dir1 (link 346581)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_000661_5_linkid_58380.png"><img src="evaluation/device_reports/device_FHA_08_000661_5_linkid_58380.png" width="100%"></a><br><sub>661 dir5 (link 58380)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_100331_3_linkid_10466.png"><img src="evaluation/device_reports/device_FHA_08_100331_3_linkid_10466.png" width="100%"></a><br><sub>100331 dir3 (link 10466)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_100331_7_linkid_130260.png"><img src="evaluation/device_reports/device_FHA_08_100331_7_linkid_130260.png" width="100%"></a><br><sub>100331 dir7 (link 130260)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_100990_1_linkid_21398.png"><img src="evaluation/device_reports/device_FHA_08_100990_1_linkid_21398.png" width="100%"></a><br><sub>100990 dir1 (link 21398)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_100990_5_linkid_150613.png"><img src="evaluation/device_reports/device_FHA_08_100990_5_linkid_150613.png" width="100%"></a><br><sub>100990 dir5 (link 150613)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_101018_1_linkid_334250.png"><img src="evaluation/device_reports/device_FHA_08_101018_1_linkid_334250.png" width="100%"></a><br><sub>101018 dir1 (link 334250)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_101018_5_linkid_333858.png"><img src="evaluation/device_reports/device_FHA_08_101018_5_linkid_333858.png" width="100%"></a><br><sub>101018 dir5 (link 333858)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_101702_3_linkid_173728.png"><img src="evaluation/device_reports/device_FHA_08_101702_3_linkid_173728.png" width="100%"></a><br><sub>101702 dir3 (link 173728)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_101702_7_linkid_173729.png"><img src="evaluation/device_reports/device_FHA_08_101702_7_linkid_173729.png" width="100%"></a><br><sub>101702 dir7 (link 173729)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103078_3_linkid_190899.png"><img src="evaluation/device_reports/device_FHA_08_103078_3_linkid_190899.png" width="100%"></a><br><sub>103078 dir3 (link 190899)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103078_7_linkid_343403.png"><img src="evaluation/device_reports/device_FHA_08_103078_7_linkid_343403.png" width="100%"></a><br><sub>103078 dir7 (link 343403)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103380_3_linkid_234577.png"><img src="evaluation/device_reports/device_FHA_08_103380_3_linkid_234577.png" width="100%"></a><br><sub>103380 dir3 (link 234577)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103380_7_linkid_391324.png"><img src="evaluation/device_reports/device_FHA_08_103380_7_linkid_391324.png" width="100%"></a><br><sub>103380 dir7 (link 391324)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103387_3_linkid_213569.png"><img src="evaluation/device_reports/device_FHA_08_103387_3_linkid_213569.png" width="100%"></a><br><sub>103387 dir3 (link 213569)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103387_7_linkid_53512.png"><img src="evaluation/device_reports/device_FHA_08_103387_7_linkid_53512.png" width="100%"></a><br><sub>103387 dir7 (link 53512)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103608_1_linkid_390263.png"><img src="evaluation/device_reports/device_FHA_08_103608_1_linkid_390263.png" width="100%"></a><br><sub>103608 dir1 (link 390263)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103608_5_linkid_34444.png"><img src="evaluation/device_reports/device_FHA_08_103608_5_linkid_34444.png" width="100%"></a><br><sub>103608 dir5 (link 34444)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103926_1_linkid_139081.png"><img src="evaluation/device_reports/device_FHA_08_103926_1_linkid_139081.png" width="100%"></a><br><sub>103926 dir1 (link 139081)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_103926_5_linkid_139082.png"><img src="evaluation/device_reports/device_FHA_08_103926_5_linkid_139082.png" width="100%"></a><br><sub>103926 dir5 (link 139082)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_104376_1_linkid_305155.png"><img src="evaluation/device_reports/device_FHA_08_104376_1_linkid_305155.png" width="100%"></a><br><sub>104376 dir1 (link 305155)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_104376_5_linkid_176586.png"><img src="evaluation/device_reports/device_FHA_08_104376_5_linkid_176586.png" width="100%"></a><br><sub>104376 dir5 (link 176586)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_105029_1_linkid_219391.png"><img src="evaluation/device_reports/device_FHA_08_105029_1_linkid_219391.png" width="100%"></a><br><sub>105029 dir1 (link 219391)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_08_105029_5_linkid_342672.png"><img src="evaluation/device_reports/device_FHA_08_105029_5_linkid_342672.png" width="100%"></a><br><sub>105029 dir5 (link 342672)</sub></td>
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
