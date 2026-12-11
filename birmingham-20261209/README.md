# Birmingham, AL experiment — 2026-12-09

A Tareek run for Jefferson and Shelby counties (Birmingham), compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Birmingham keeps the knobs of its example, **1.15**. The total is **0.867** with a sample of 10% (the example at 25% gave 0.861).

The run of the same region before the campaign was the example `birmingham-20261201`
(25% sample, 16-CPU server). This run replaces it; the old folder is in the git history of this repository.

- **Experiment ID:** `bham_p10_k115_10iter`
- **Region:** 2 Alabama counties — Jefferson (`01073`, Birmingham) and Shelby (`01117`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~33 min total (plans 8 min, MATSim 8 min, evaluation 7 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | `birmingham-20261201` (before the campaign) | This run |
|---|---:|---:|
| Sample | 25% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 274,419 | 109,684 |
| Count total (sim/obs) | 0.861 | **0.867** |
| Per-station ratio CV | 0.571 | 0.568 |
| Correlation | 0.904 | 0.909 |
| Trips per person (NHTS ratio) | 0.826 | 0.826 |

The two runs differ only in the campaign settings: the sample (25% to 10%), the threads and heap, a network built again, and the GTFS feed age. The level and the spread stay almost the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/birmingham-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/birmingham-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `birmingham-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.09, rail 0.06 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | Birmingham Jefferson County Transit Authority (MAX), Capital Trailways | Mobility Database |
| Shops, schools and other places | from the Alabama OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

21,992 agents (20.1% of all agents) cross the region boundary: 10,952 visitors, 8,096
residents who go out and come back, and 2,944 through cars. The level comes from the
HPMS car volume at the boundary stations (217,618 car crossings per weekday, against
193,447 from NextGen: ×1.12).

### Trucks

21,186 truck trips: 3,014 inbound, 3,016 outbound, 963 through and 14,193 internal.
Trucks are 24.2% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/birmingham-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/birmingham-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_events.xml.gz?download=true) | 325.7 MB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_network.xml.gz?download=true) | 6.8 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_transitSchedule.xml.gz?download=true) | 199 KB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/counts.xml?download=true) | 32 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_plans.xml.gz?download=true) | 82.7 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_persons.csv.gz?download=true) | 2.0 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_trips.csv.gz?download=true) | 8.9 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_legs.csv.gz?download=true) | 7.7 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/output_transitVehicles.xml.gz?download=true) | 2 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/birmingham-20261209/10.linkstats.txt.gz?download=true) | 13.8 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "birmingham-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/birmingham-20261209/config_used.json config/birmingham.json
python run_experiment.py --config config/birmingham.json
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
makes them again from the config. The first run downloads the Alabama OSM extract,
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
- [`experiment_20261209_094157.log`](experiment_20261209_094157.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (2 counties) | 893,851 |
| Agents simulated | 109,684 (19,096 work · 47,410 non-work · 21,992 outside · 21,186 trucks) |
| Stuck agents | 47 (0.0%) |
| Network | 89,851 nodes · 204,379 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 68.3% · ride 22.2% · school bus 7.0% · walk 1.5% · pt 1.0% |

---

## Headline results

Simulated against observed link volumes at **35 directional counts** (19 count sites,
840 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.867** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.832 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.568 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.909 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 30.2% | > 85% | CHECK |
| MAE / RMSE | 370 / 562 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.58 |
| Morning | 4–9 | 0.78 |
| Midday | 10–17 | 0.89 |
| Evening | 18–23 | 0.97 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.90 | 2.82 | 1.03 |
| Mean trip length (km) | 14.9 | 13.7 | 1.08 |
| Median trip length (km) | 9.6 | 6.9 | 1.38 |
| Car share (driver) | 68.7% | 64.1% | +4.6 pp |
| Ride share (passenger) | 22.2% | 23.3% | -1.1 pp |
| Transit share | 0.4% | 1.5% | -1.1 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 2 of the 35 counts are above 1.1, 7 are between 0.9 and 1.1, and 26 are below 0.9.
  The middle 80% of the counts are between 0.70 and 1.00.
- The lowest counts: `426 dir1` (0.06), `426 dir5` (0.21), `146 dir1` (0.56), `115 dir1` (0.70). The highest: `1401 dir5` (3.04), `21382 dir1` (2.70), `129 dir1` (1.09).
- The two highest (`21382` and `1401`, ×2.7 and ×3.0) are ramp counts on the main lanes with only one lane less than the link, so the count rules keep them. The lowest is a residential street (`426`, 5th Avenue, ×0.06 and ×0.21). These are the same stations as in the example of 2026-12-01.
- **The night is low (0.58)**, as in the other regions: the plans have few trips between midnight and 4 h.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/birmingham-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000114_1_linkid_14240.png"><img src="evaluation/device_reports/device_FHA_01_000114_1_linkid_14240.png" width="100%"></a><br><sub>114 dir1 (link 14240)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000114_5_linkid_57301.png"><img src="evaluation/device_reports/device_FHA_01_000114_5_linkid_57301.png" width="100%"></a><br><sub>114 dir5 (link 57301)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000115_1_linkid_14256.png"><img src="evaluation/device_reports/device_FHA_01_000115_1_linkid_14256.png" width="100%"></a><br><sub>115 dir1 (link 14256)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000115_5_linkid_81860.png"><img src="evaluation/device_reports/device_FHA_01_000115_5_linkid_81860.png" width="100%"></a><br><sub>115 dir5 (link 81860)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000116_1_linkid_176314.png"><img src="evaluation/device_reports/device_FHA_01_000116_1_linkid_176314.png" width="100%"></a><br><sub>116 dir1 (link 176314)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000116_5_linkid_18294.png"><img src="evaluation/device_reports/device_FHA_01_000116_5_linkid_18294.png" width="100%"></a><br><sub>116 dir5 (link 18294)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000117_1_linkid_62831.png"><img src="evaluation/device_reports/device_FHA_01_000117_1_linkid_62831.png" width="100%"></a><br><sub>117 dir1 (link 62831)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000117_5_linkid_159046.png"><img src="evaluation/device_reports/device_FHA_01_000117_5_linkid_159046.png" width="100%"></a><br><sub>117 dir5 (link 159046)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000118_1_linkid_66619.png"><img src="evaluation/device_reports/device_FHA_01_000118_1_linkid_66619.png" width="100%"></a><br><sub>118 dir1 (link 66619)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000118_5_linkid_76481.png"><img src="evaluation/device_reports/device_FHA_01_000118_5_linkid_76481.png" width="100%"></a><br><sub>118 dir5 (link 76481)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000119_1_linkid_141936.png"><img src="evaluation/device_reports/device_FHA_01_000119_1_linkid_141936.png" width="100%"></a><br><sub>119 dir1 (link 141936)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000119_5_linkid_155974.png"><img src="evaluation/device_reports/device_FHA_01_000119_5_linkid_155974.png" width="100%"></a><br><sub>119 dir5 (link 155974)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000122_1_linkid_76679.png"><img src="evaluation/device_reports/device_FHA_01_000122_1_linkid_76679.png" width="100%"></a><br><sub>122 dir1 (link 76679)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000122_5_linkid_76614.png"><img src="evaluation/device_reports/device_FHA_01_000122_5_linkid_76614.png" width="100%"></a><br><sub>122 dir5 (link 76614)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000123_1_linkid_62751.png"><img src="evaluation/device_reports/device_FHA_01_000123_1_linkid_62751.png" width="100%"></a><br><sub>123 dir1 (link 62751)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000123_5_linkid_176307.png"><img src="evaluation/device_reports/device_FHA_01_000123_5_linkid_176307.png" width="100%"></a><br><sub>123 dir5 (link 176307)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000129_1_linkid_62312.png"><img src="evaluation/device_reports/device_FHA_01_000129_1_linkid_62312.png" width="100%"></a><br><sub>129 dir1 (link 62312)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000129_5_linkid_175052.png"><img src="evaluation/device_reports/device_FHA_01_000129_5_linkid_175052.png" width="100%"></a><br><sub>129 dir5 (link 175052)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000134_1_linkid_79982.png"><img src="evaluation/device_reports/device_FHA_01_000134_1_linkid_79982.png" width="100%"></a><br><sub>134 dir1 (link 79982)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000134_5_linkid_79983.png"><img src="evaluation/device_reports/device_FHA_01_000134_5_linkid_79983.png" width="100%"></a><br><sub>134 dir5 (link 79983)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000146_1_linkid_194566.png"><img src="evaluation/device_reports/device_FHA_01_000146_1_linkid_194566.png" width="100%"></a><br><sub>146 dir1 (link 194566)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000148_1_linkid_26653.png"><img src="evaluation/device_reports/device_FHA_01_000148_1_linkid_26653.png" width="100%"></a><br><sub>148 dir1 (link 26653)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000148_5_linkid_24792.png"><img src="evaluation/device_reports/device_FHA_01_000148_5_linkid_24792.png" width="100%"></a><br><sub>148 dir5 (link 24792)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000422_3_linkid_98424.png"><img src="evaluation/device_reports/device_FHA_01_000422_3_linkid_98424.png" width="100%"></a><br><sub>422 dir3 (link 98424)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000422_7_linkid_98425.png"><img src="evaluation/device_reports/device_FHA_01_000422_7_linkid_98425.png" width="100%"></a><br><sub>422 dir7 (link 98425)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000426_1_linkid_175311.png"><img src="evaluation/device_reports/device_FHA_01_000426_1_linkid_175311.png" width="100%"></a><br><sub>426 dir1 (link 175311)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000426_5_linkid_175310.png"><img src="evaluation/device_reports/device_FHA_01_000426_5_linkid_175310.png" width="100%"></a><br><sub>426 dir5 (link 175310)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000701_3_linkid_48269.png"><img src="evaluation/device_reports/device_FHA_01_000701_3_linkid_48269.png" width="100%"></a><br><sub>701 dir3 (link 48269)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000701_7_linkid_16819.png"><img src="evaluation/device_reports/device_FHA_01_000701_7_linkid_16819.png" width="100%"></a><br><sub>701 dir7 (link 16819)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000717_1_linkid_202744.png"><img src="evaluation/device_reports/device_FHA_01_000717_1_linkid_202744.png" width="100%"></a><br><sub>717 dir1 (link 202744)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_000717_5_linkid_62531.png"><img src="evaluation/device_reports/device_FHA_01_000717_5_linkid_62531.png" width="100%"></a><br><sub>717 dir5 (link 62531)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_001384_1_linkid_79986.png"><img src="evaluation/device_reports/device_FHA_01_001384_1_linkid_79986.png" width="100%"></a><br><sub>1384 dir1 (link 79986)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_001401_5_linkid_78445.png"><img src="evaluation/device_reports/device_FHA_01_001401_5_linkid_78445.png" width="100%"></a><br><sub>1401 dir5 (link 78445)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_01_021382_1_linkid_203612.png"><img src="evaluation/device_reports/device_FHA_01_021382_1_linkid_203612.png" width="100%"></a><br><sub>21382 dir1 (link 203612)</sub></td>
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
