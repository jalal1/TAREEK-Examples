# Chicago, IL experiment — 2026-12-09

A Tareek run for Chicago, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Chicago keeps the knobs of its example, **1.50** (a first run with 1.15 gave 0.754). The total is **0.841** with a sample of 10% (the example at 6% gave 0.871).

The example [chicago-20261203](../chicago-20261203/) is the run of the same region before the
campaign (6% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `chi_p10_k150_10iter`
- **Region:** 3 Illinois counties — Cook (`17031`), DuPage (`17043`), Lake (`17097`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.50, `nonwork_trip_share` 1.50
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~3 h 32 min total (plans 32 min, MATSim 2 h 24 min, evaluation 21 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [chicago-20261203](../chicago-20261203/) | This run |
|---|---:|---:|
| Sample | 6% | 10% |
| Knobs | 1.50 | 1.50 |
| Agents | 528,907 | 881,525 |
| Count total (sim/obs) | 0.871 | **0.841** |
| Per-station ratio CV | 0.394 | 0.394 |
| Correlation | 0.915 | 0.926 |
| Trips per person (NHTS ratio) | 1.034 | 1.033 |

The two runs differ only in the campaign settings: the sample (6% to 10%), the threads and heap and the GTFS feed age. The total is a little lower (0.871 to 0.841) and the spread is the same (CV 0.394).

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/chicago-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/chicago-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `chicago-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.12, rail 0.13 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | CTA (bus and rail), Metra, Pace | Mobility Database |
| Shops, schools and other places | from the Illinois OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

147,693 agents (16.8% of all agents) cross the region boundary: 84,664 visitors, 61,986
residents who go out and come back, and 1,043 through cars. The level comes from the
HPMS car volume at the boundary stations (1,472,002 car crossings per weekday, against
957,724 from NextGen: ×1.54).

### Trucks

67,667 truck trips: 12,243 inbound, 10,806 outbound, 2,900 through and 41,718 internal.
Trucks are 9.2% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/chicago-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/chicago-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_events.xml.gz?download=true) | 3.4 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_network.xml.gz?download=true) | 22.7 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_transitSchedule.xml.gz?download=true) | 12.2 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/counts.xml?download=true) | 31 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_plans.xml.gz?download=true) | 1.3 GB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_persons.csv.gz?download=true) | 17.0 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_trips.csv.gz?download=true) | 87.5 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_legs.csv.gz?download=true) | 97.0 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/output_transitVehicles.xml.gz?download=true) | 57 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261209/10.linkstats.txt.gz?download=true) | 58.2 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "chicago-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/chicago-20261209/config_used.json config/chicago.json
python run_experiment.py --config config/chicago.json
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
makes them again from the config. The first run downloads the Illinois OSM extract,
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
- [`experiment_20261210_024439.log`](experiment_20261210_024439.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 6,921,456 |
| Agents simulated | 881,525 (225,357 work · 440,808 non-work · 147,693 outside · 67,667 trucks) |
| Stuck agents | 9,908 (1.1%) |
| Network | 269,272 nodes · 643,028 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 67.2% · ride 19.8% · school bus 5.2% · walk 1.3% · pt 6.6% |

---

## Headline results

Simulated against observed link volumes at **34 directional counts** (19 count sites,
816 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.841** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.825 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.394 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.926 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 35.3% | > 85% | CHECK |
| MAE / RMSE | 268 / 464 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.25 |
| Morning | 4–9 | 0.81 |
| Midday | 10–17 | 0.86 |
| Evening | 18–23 | 0.92 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 13.2 | 13.7 | 0.96 |
| Median trip length (km) | 7.6 | 6.9 | 1.09 |
| Car share (driver) | 64.7% | 64.1% | +0.6 pp |
| Ride share (passenger) | 19.9% | 23.3% | -3.4 pp |
| Transit share | 7.3% | 1.5% | +5.8 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 7 of the 34 counts are above 1.1, 6 are between 0.9 and 1.1, and 21 are below 0.9.
  The middle 80% of the counts are between 0.42 and 1.37.
- The lowest counts: `1530 dir7` (0.20), `1530 dir3` (0.26), `1190 dir5` (0.37), `1190 dir1` (0.42). The highest: `1270 dir3` (1.56), `1210 dir3` (1.41), `1050 dir1` (1.38).
- **Most stations are under the counts** (21 of 34 below 0.9, 7 above 1.1), so the total of 0.841 is a level gap, not a few corridors.
- **The night is low (0.25)**, as in all regions, and the morning (0.81) is below the evening (0.92).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/chicago-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001050_1_linkid_430023.png"><img src="evaluation/device_reports/device_FHA_17_001050_1_linkid_430023.png" width="100%"></a><br><sub>1050 dir1 (link 430023)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001050_5_linkid_430021.png"><img src="evaluation/device_reports/device_FHA_17_001050_5_linkid_430021.png" width="100%"></a><br><sub>1050 dir5 (link 430021)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001121_1_linkid_88952.png"><img src="evaluation/device_reports/device_FHA_17_001121_1_linkid_88952.png" width="100%"></a><br><sub>1121 dir1 (link 88952)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001125_5_linkid_562926.png"><img src="evaluation/device_reports/device_FHA_17_001125_5_linkid_562926.png" width="100%"></a><br><sub>1125 dir5 (link 562926)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001170_1_linkid_647413.png"><img src="evaluation/device_reports/device_FHA_17_001170_1_linkid_647413.png" width="100%"></a><br><sub>1170 dir1 (link 647413)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001170_5_linkid_647412.png"><img src="evaluation/device_reports/device_FHA_17_001170_5_linkid_647412.png" width="100%"></a><br><sub>1170 dir5 (link 647412)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001180_3_linkid_539722.png"><img src="evaluation/device_reports/device_FHA_17_001180_3_linkid_539722.png" width="100%"></a><br><sub>1180 dir3 (link 539722)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001180_7_linkid_539721.png"><img src="evaluation/device_reports/device_FHA_17_001180_7_linkid_539721.png" width="100%"></a><br><sub>1180 dir7 (link 539721)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001190_1_linkid_140698.png"><img src="evaluation/device_reports/device_FHA_17_001190_1_linkid_140698.png" width="100%"></a><br><sub>1190 dir1 (link 140698)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001190_5_linkid_140699.png"><img src="evaluation/device_reports/device_FHA_17_001190_5_linkid_140699.png" width="100%"></a><br><sub>1190 dir5 (link 140699)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001200_1_linkid_286373.png"><img src="evaluation/device_reports/device_FHA_17_001200_1_linkid_286373.png" width="100%"></a><br><sub>1200 dir1 (link 286373)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001200_5_linkid_286372.png"><img src="evaluation/device_reports/device_FHA_17_001200_5_linkid_286372.png" width="100%"></a><br><sub>1200 dir5 (link 286372)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001210_3_linkid_340598.png"><img src="evaluation/device_reports/device_FHA_17_001210_3_linkid_340598.png" width="100%"></a><br><sub>1210 dir3 (link 340598)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001210_7_linkid_340597.png"><img src="evaluation/device_reports/device_FHA_17_001210_7_linkid_340597.png" width="100%"></a><br><sub>1210 dir7 (link 340597)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001270_3_linkid_21555.png"><img src="evaluation/device_reports/device_FHA_17_001270_3_linkid_21555.png" width="100%"></a><br><sub>1270 dir3 (link 21555)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001270_7_linkid_21556.png"><img src="evaluation/device_reports/device_FHA_17_001270_7_linkid_21556.png" width="100%"></a><br><sub>1270 dir7 (link 21556)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001280_1_linkid_23943.png"><img src="evaluation/device_reports/device_FHA_17_001280_1_linkid_23943.png" width="100%"></a><br><sub>1280 dir1 (link 23943)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001280_5_linkid_23944.png"><img src="evaluation/device_reports/device_FHA_17_001280_5_linkid_23944.png" width="100%"></a><br><sub>1280 dir5 (link 23944)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001310_1_linkid_374509.png"><img src="evaluation/device_reports/device_FHA_17_001310_1_linkid_374509.png" width="100%"></a><br><sub>1310 dir1 (link 374509)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001310_5_linkid_321196.png"><img src="evaluation/device_reports/device_FHA_17_001310_5_linkid_321196.png" width="100%"></a><br><sub>1310 dir5 (link 321196)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001320_3_linkid_487320.png"><img src="evaluation/device_reports/device_FHA_17_001320_3_linkid_487320.png" width="100%"></a><br><sub>1320 dir3 (link 487320)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001320_7_linkid_496973.png"><img src="evaluation/device_reports/device_FHA_17_001320_7_linkid_496973.png" width="100%"></a><br><sub>1320 dir7 (link 496973)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001340_1_linkid_343082.png"><img src="evaluation/device_reports/device_FHA_17_001340_1_linkid_343082.png" width="100%"></a><br><sub>1340 dir1 (link 343082)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001340_5_linkid_333300.png"><img src="evaluation/device_reports/device_FHA_17_001340_5_linkid_333300.png" width="100%"></a><br><sub>1340 dir5 (link 333300)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001350_1_linkid_445117.png"><img src="evaluation/device_reports/device_FHA_17_001350_1_linkid_445117.png" width="100%"></a><br><sub>1350 dir1 (link 445117)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001350_5_linkid_445118.png"><img src="evaluation/device_reports/device_FHA_17_001350_5_linkid_445118.png" width="100%"></a><br><sub>1350 dir5 (link 445118)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001500_1_linkid_193379.png"><img src="evaluation/device_reports/device_FHA_17_001500_1_linkid_193379.png" width="100%"></a><br><sub>1500 dir1 (link 193379)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001500_5_linkid_193378.png"><img src="evaluation/device_reports/device_FHA_17_001500_5_linkid_193378.png" width="100%"></a><br><sub>1500 dir5 (link 193378)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001520_3_linkid_20088.png"><img src="evaluation/device_reports/device_FHA_17_001520_3_linkid_20088.png" width="100%"></a><br><sub>1520 dir3 (link 20088)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001520_7_linkid_20115.png"><img src="evaluation/device_reports/device_FHA_17_001520_7_linkid_20115.png" width="100%"></a><br><sub>1520 dir7 (link 20115)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001530_3_linkid_282627.png"><img src="evaluation/device_reports/device_FHA_17_001530_3_linkid_282627.png" width="100%"></a><br><sub>1530 dir3 (link 282627)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001530_7_linkid_282628.png"><img src="evaluation/device_reports/device_FHA_17_001530_7_linkid_282628.png" width="100%"></a><br><sub>1530 dir7 (link 282628)</sub></td>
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
