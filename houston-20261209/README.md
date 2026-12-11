# Houston, TX experiment — 2026-12-09

A Tareek run for Houston, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Houston keeps the knobs of its example, **1.45**. The total is **0.808** with a sample of 10% (the example at 8% gave 0.811), just above the campaign bar of 0.8.

The example [houston-20261202](../houston-20261202/) is the run of the same region before the
campaign (8% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `hou_p10_k145_10iter`
- **Region:** Harris, Fort Bend and Montgomery counties, Texas (`48201`, `48157`, `48339`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.45, `nonwork_trip_share` 1.45
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~2 h 43 min total (plans 22 min, MATSim 1 h 47 min, evaluation 24 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [houston-20261202](../houston-20261202/) | This run |
|---|---:|---:|
| Sample | 8% | 10% |
| Knobs | 1.45 | 1.45 |
| Agents | 593,381 | 742,306 |
| Count total (sim/obs) | 0.811 | **0.808** |
| Per-station ratio CV | 0.292 | 0.293 |
| Correlation | 0.827 | 0.830 |
| Trips per person (NHTS ratio) | 1.033 | 1.033 |

The two runs differ only in the campaign settings: the sample (8% to 10%), the threads and heap and the GTFS feed age. The level and the spread stay the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/houston-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/houston-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `houston-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.02, rail 0.001 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | METRO Houston (bus and light rail), Fort Bend County Transit, Connect Transit | Mobility Database |
| Shops, schools and other places | from the Texas OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

100,786 agents (13.6% of all agents) cross the region boundary: 52,870 visitors, 45,421
residents who go out and come back, and 2,495 through cars. The level comes from the
HPMS car volume at the boundary stations (1,016,889 car crossings per weekday, against
312,557 from NextGen: ×3.25).

### Trucks

82,195 truck trips: 11,485 inbound, 12,640 outbound, 2,241 through and 55,829 internal.
Trucks are 12.8% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/houston-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/houston-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_events.xml.gz?download=true) | 2.8 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_network.xml.gz?download=true) | 30.5 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_transitSchedule.xml.gz?download=true) | 3.0 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/counts.xml?download=true) | 17 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_plans.xml.gz?download=true) | 839.4 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_persons.csv.gz?download=true) | 14.3 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_trips.csv.gz?download=true) | 69.8 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_legs.csv.gz?download=true) | 61.4 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/output_transitVehicles.xml.gz?download=true) | 24 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/houston-20261209/10.linkstats.txt.gz?download=true) | 58.0 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "houston-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/houston-20261209/config_used.json config/houston.json
python run_experiment.py --config config/houston.json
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
makes them again from the config. The first run downloads the Texas OSM extract,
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
- [`experiment_20261209_235805.log`](experiment_20261209_235805.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 6,174,286 |
| Agents simulated | 742,306 (179,082 work · 380,243 non-work · 100,786 outside · 82,195 trucks) |
| Stuck agents | 1,286 (0.2%) |
| Network | 375,069 nodes · 830,286 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 69.9% · ride 21.7% · school bus 6.4% · walk 1.4% · pt 0.6% |

---

## Headline results

Simulated against observed link volumes at **18 directional counts** (9 count sites,
432 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.808** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.807 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.293 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.830 | > 0.85 | CHECK |
| % hourly counts with GEH < 5 | 9.3% | > 85% | CHECK |
| MAE / RMSE | 1,315 / 1,663 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.17 |
| Morning | 4–9 | 0.77 |
| Midday | 10–17 | 0.90 |
| Evening | 18–23 | 0.77 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 14.7 | 13.7 | 1.08 |
| Median trip length (km) | 8.8 | 6.9 | 1.27 |
| Car share (driver) | 69.5% | 64.1% | +5.4 pp |
| Ride share (passenger) | 21.7% | 23.3% | -1.6 pp |
| Transit share | 0.9% | 1.5% | -0.6 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 3 of the 18 counts are above 1.1, 3 are between 0.9 and 1.1, and 12 are below 0.9.
  The middle 80% of the counts are between 0.44 and 1.10.
- The lowest counts: `S3 dir7` (0.38), `S3 dir3` (0.44), `A226 dir1` (0.47), `A125 dir3` (0.55). The highest: `S157 dir3` (1.19), `S258 dir1` (1.13), `S258 dir5` (1.10).
- **The total is just above the bar (0.808)**, and the trips per traveller match the NHTS survey (1.03, residents only); the knobs give plans for 90.6% of the residents, against 72.0% who travel on a day in the survey. Houston has only 18 count stations, so each station weighs much in the totals.
- **The night is low (0.17)**, as in all regions, and the morning (0.77) and evening (0.77) are below the midday (0.90).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/houston-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_0000S3_3_linkid_201997.png"><img src="evaluation/device_reports/device_FHA_48_0000S3_3_linkid_201997.png" width="100%"></a><br><sub>S3 dir3 (link 201997)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_0000S3_7_linkid_788560.png"><img src="evaluation/device_reports/device_FHA_48_0000S3_7_linkid_788560.png" width="100%"></a><br><sub>S3 dir7 (link 788560)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A125_3_linkid_710181.png"><img src="evaluation/device_reports/device_FHA_48_00A125_3_linkid_710181.png" width="100%"></a><br><sub>A125 dir3 (link 710181)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A125_7_linkid_37101.png"><img src="evaluation/device_reports/device_FHA_48_00A125_7_linkid_37101.png" width="100%"></a><br><sub>A125 dir7 (link 37101)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A226_1_linkid_531031.png"><img src="evaluation/device_reports/device_FHA_48_00A226_1_linkid_531031.png" width="100%"></a><br><sub>A226 dir1 (link 531031)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A226_5_linkid_244851.png"><img src="evaluation/device_reports/device_FHA_48_00A226_5_linkid_244851.png" width="100%"></a><br><sub>A226 dir5 (link 244851)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A316_1_linkid_686287.png"><img src="evaluation/device_reports/device_FHA_48_00A316_1_linkid_686287.png" width="100%"></a><br><sub>A316 dir1 (link 686287)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A316_5_linkid_210730.png"><img src="evaluation/device_reports/device_FHA_48_00A316_5_linkid_210730.png" width="100%"></a><br><sub>A316 dir5 (link 210730)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S140_1_linkid_752443.png"><img src="evaluation/device_reports/device_FHA_48_00S140_1_linkid_752443.png" width="100%"></a><br><sub>S140 dir1 (link 752443)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S140_5_linkid_531155.png"><img src="evaluation/device_reports/device_FHA_48_00S140_5_linkid_531155.png" width="100%"></a><br><sub>S140 dir5 (link 531155)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S155_3_linkid_152332.png"><img src="evaluation/device_reports/device_FHA_48_00S155_3_linkid_152332.png" width="100%"></a><br><sub>S155 dir3 (link 152332)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S155_7_linkid_253648.png"><img src="evaluation/device_reports/device_FHA_48_00S155_7_linkid_253648.png" width="100%"></a><br><sub>S155 dir7 (link 253648)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S157_3_linkid_433054.png"><img src="evaluation/device_reports/device_FHA_48_00S157_3_linkid_433054.png" width="100%"></a><br><sub>S157 dir3 (link 433054)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S157_7_linkid_117257.png"><img src="evaluation/device_reports/device_FHA_48_00S157_7_linkid_117257.png" width="100%"></a><br><sub>S157 dir7 (link 117257)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S165_3_linkid_368375.png"><img src="evaluation/device_reports/device_FHA_48_00S165_3_linkid_368375.png" width="100%"></a><br><sub>S165 dir3 (link 368375)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S165_7_linkid_377301.png"><img src="evaluation/device_reports/device_FHA_48_00S165_7_linkid_377301.png" width="100%"></a><br><sub>S165 dir7 (link 377301)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S258_1_linkid_681691.png"><img src="evaluation/device_reports/device_FHA_48_00S258_1_linkid_681691.png" width="100%"></a><br><sub>S258 dir1 (link 681691)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S258_5_linkid_42450.png"><img src="evaluation/device_reports/device_FHA_48_00S258_5_linkid_42450.png" width="100%"></a><br><sub>S258 dir5 (link 42450)</sub></td>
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
