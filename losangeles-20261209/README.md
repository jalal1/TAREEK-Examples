# Los Angeles, CA experiment — 2026-12-09

A Tareek run for Los Angeles, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Los Angeles keeps the knobs of its example, **1.50** (a first run with 1.15 gave 0.755). The total is **0.811** with a sample of 10% (the example at 2.5% gave 0.825 with the same count set), just above the campaign bar of 0.8.

The example [losangeles-20261202](../losangeles-20261202/) is the run of the same region before the
campaign (2% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `la_p10_k150_10iter`
- **Region:** 2 California counties — Los Angeles (`06037`), Orange (`06059`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.50, `nonwork_trip_share` 1.50
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~8 h 46 min total (plans 54 min, MATSim 6 h 30 min, evaluation 45 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [losangeles-20261202](../losangeles-20261202/) | This run |
|---|---:|---:|
| Sample | 2.5% | 10% |
| Knobs | 1.50 | 1.50 |
| Agents | 432,577 | 1,731,889 |
| Count total (sim/obs) | 0.825 | **0.811** |
| Per-station ratio CV | 0.334 | 0.352 |
| Correlation | 0.836 | 0.798 |
| Trips per person (NHTS ratio) | 1.033 | 1.033 |

The two runs differ only in the campaign settings: the sample (2.5% to 10%), the threads and heap and the GTFS feed age. The level and the spread stay about the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/losangeles-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/losangeles-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `losangeles-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.03, rail 0.01 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | LA Metro (bus and rail), Metrolink, OCTA, Big Blue Bus, Foothill Transit, Long Beach Transit, LADOT and the city lines | Mobility Database |
| Shops, schools and other places | from the California OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

156,485 agents (9.0% of all agents) cross the region boundary: 82,518 visitors, 70,243
residents who go out and come back, and 3,724 through cars. The level comes from the
HPMS car volume at the boundary stations (1,617,040 car crossings per weekday, against
1,152,543 from NextGen: ×1.40).

### Trucks

310,495 truck trips: 20,013 inbound, 15,851 outbound, 4,870 through and 269,761 internal.
Trucks are 17.9% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/losangeles-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/losangeles-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_events.xml.gz?download=true) | 7.3 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_network.xml.gz?download=true) | 41.3 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_transitSchedule.xml.gz?download=true) | 20.6 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/counts.xml?download=true) | 30 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_plans.xml.gz?download=true) | 2.6 GB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_persons.csv.gz?download=true) | 33.4 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_trips.csv.gz?download=true) | 161.4 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_legs.csv.gz?download=true) | 157.0 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/output_transitVehicles.xml.gz?download=true) | 39 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/losangeles-20261209/10.linkstats.txt.gz?download=true) | 100.7 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "losangeles-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/losangeles-20261209/config_used.json config/losangeles.json
python run_experiment.py --config config/losangeles.json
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
makes them again from the config. The first run downloads the California OSM extract,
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
- [`experiment_20261210_140313.log`](experiment_20261210_140313.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (2 counties) | 13,205,523 |
| Agents simulated | 1,731,889 (419,808 work · 845,101 non-work · 156,485 outside · 310,495 trucks) |
| Stuck agents | 52,968 (3.1%) |
| Network | 491,846 nodes · 1,100,932 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 70.4% · ride 20.7% · school bus 5.3% · walk 1.4% · pt 2.2% |

---

## Headline results

Simulated against observed link volumes at **32 directional counts** (21 count sites,
768 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.811** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.839 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.352 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.798 | > 0.85 | CHECK |
| % hourly counts with GEH < 5 | 12.0% | > 85% | CHECK |
| MAE / RMSE | 1,362 / 1,878 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.27 |
| Morning | 4–9 | 0.77 |
| Midday | 10–17 | 0.86 |
| Evening | 18–23 | 0.85 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 13.9 | 13.7 | 1.02 |
| Median trip length (km) | 8.0 | 6.9 | 1.15 |
| Car share (driver) | 68.5% | 64.1% | +4.4 pp |
| Ride share (passenger) | 20.9% | 23.3% | -2.3 pp |
| Transit share | 2.8% | 1.5% | +1.2 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 8 of the 32 counts are above 1.1, 4 are between 0.9 and 1.1, and 20 are below 0.9.
  The middle 80% of the counts are between 0.44 and 1.26.
- The lowest counts: `71280 dir7` (0.35), `129050 dir1` (0.41), `71280 dir3` (0.41), `129010 dir1` (0.44). The highest: `79020 dir5` (1.41), `73600 dir5` (1.38), `126230 dir5` (1.31).
- **The total is just above the bar (0.811)**, and most stations are under the counts (20 of 32 below 0.9, 8 above 1.1): a level gap, as in the example.
- **The night is low (0.27)**, as in all regions, and the morning (0.77) is below the midday (0.86) and the evening (0.85).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/losangeles-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_070540_3_linkid_784993.png"><img src="evaluation/device_reports/device_FHA_06_070540_3_linkid_784993.png" width="100%"></a><br><sub>70540 dir3 (link 784993)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_070540_7_linkid_866457.png"><img src="evaluation/device_reports/device_FHA_06_070540_7_linkid_866457.png" width="100%"></a><br><sub>70540 dir7 (link 866457)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_071280_3_linkid_839652.png"><img src="evaluation/device_reports/device_FHA_06_071280_3_linkid_839652.png" width="100%"></a><br><sub>71280 dir3 (link 839652)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_071280_7_linkid_839654.png"><img src="evaluation/device_reports/device_FHA_06_071280_7_linkid_839654.png" width="100%"></a><br><sub>71280 dir7 (link 839654)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_071730_3_linkid_367556.png"><img src="evaluation/device_reports/device_FHA_06_071730_3_linkid_367556.png" width="100%"></a><br><sub>71730 dir3 (link 367556)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_072030_1_linkid_452332.png"><img src="evaluation/device_reports/device_FHA_06_072030_1_linkid_452332.png" width="100%"></a><br><sub>72030 dir1 (link 452332)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_072110_5_linkid_1047591.png"><img src="evaluation/device_reports/device_FHA_06_072110_5_linkid_1047591.png" width="100%"></a><br><sub>72110 dir5 (link 1047591)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_073600_5_linkid_89969.png"><img src="evaluation/device_reports/device_FHA_06_073600_5_linkid_89969.png" width="100%"></a><br><sub>73600 dir5 (link 89969)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_074110_1_linkid_1021322.png"><img src="evaluation/device_reports/device_FHA_06_074110_1_linkid_1021322.png" width="100%"></a><br><sub>74110 dir1 (link 1021322)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_074210_1_linkid_429919.png"><img src="evaluation/device_reports/device_FHA_06_074210_1_linkid_429919.png" width="100%"></a><br><sub>74210 dir1 (link 429919)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_074650_1_linkid_120593.png"><img src="evaluation/device_reports/device_FHA_06_074650_1_linkid_120593.png" width="100%"></a><br><sub>74650 dir1 (link 120593)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_077020_5_linkid_88205.png"><img src="evaluation/device_reports/device_FHA_06_077020_5_linkid_88205.png" width="100%"></a><br><sub>77020 dir5 (link 88205)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_077210_3_linkid_647734.png"><img src="evaluation/device_reports/device_FHA_06_077210_3_linkid_647734.png" width="100%"></a><br><sub>77210 dir3 (link 647734)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_077590_3_linkid_231024.png"><img src="evaluation/device_reports/device_FHA_06_077590_3_linkid_231024.png" width="100%"></a><br><sub>77590 dir3 (link 231024)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_077590_7_linkid_301615.png"><img src="evaluation/device_reports/device_FHA_06_077590_7_linkid_301615.png" width="100%"></a><br><sub>77590 dir7 (link 301615)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_079020_1_linkid_145673.png"><img src="evaluation/device_reports/device_FHA_06_079020_1_linkid_145673.png" width="100%"></a><br><sub>79020 dir1 (link 145673)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_079020_5_linkid_145671.png"><img src="evaluation/device_reports/device_FHA_06_079020_5_linkid_145671.png" width="100%"></a><br><sub>79020 dir5 (link 145671)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_122190_1_linkid_18558.png"><img src="evaluation/device_reports/device_FHA_06_122190_1_linkid_18558.png" width="100%"></a><br><sub>122190 dir1 (link 18558)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_122190_5_linkid_548927.png"><img src="evaluation/device_reports/device_FHA_06_122190_5_linkid_548927.png" width="100%"></a><br><sub>122190 dir5 (link 548927)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_122260_3_linkid_374186.png"><img src="evaluation/device_reports/device_FHA_06_122260_3_linkid_374186.png" width="100%"></a><br><sub>122260 dir3 (link 374186)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_122260_7_linkid_757704.png"><img src="evaluation/device_reports/device_FHA_06_122260_7_linkid_757704.png" width="100%"></a><br><sub>122260 dir7 (link 757704)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_124010_1_linkid_47252.png"><img src="evaluation/device_reports/device_FHA_06_124010_1_linkid_47252.png" width="100%"></a><br><sub>124010 dir1 (link 47252)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_124010_5_linkid_343598.png"><img src="evaluation/device_reports/device_FHA_06_124010_5_linkid_343598.png" width="100%"></a><br><sub>124010 dir5 (link 343598)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_126230_1_linkid_174004.png"><img src="evaluation/device_reports/device_FHA_06_126230_1_linkid_174004.png" width="100%"></a><br><sub>126230 dir1 (link 174004)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_126230_5_linkid_4512.png"><img src="evaluation/device_reports/device_FHA_06_126230_5_linkid_4512.png" width="100%"></a><br><sub>126230 dir5 (link 4512)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_126580_5_linkid_410511.png"><img src="evaluation/device_reports/device_FHA_06_126580_5_linkid_410511.png" width="100%"></a><br><sub>126580 dir5 (link 410511)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_126590_1_linkid_375608.png"><img src="evaluation/device_reports/device_FHA_06_126590_1_linkid_375608.png" width="100%"></a><br><sub>126590 dir1 (link 375608)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_126590_5_linkid_862620.png"><img src="evaluation/device_reports/device_FHA_06_126590_5_linkid_862620.png" width="100%"></a><br><sub>126590 dir5 (link 862620)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_129010_1_linkid_382420.png"><img src="evaluation/device_reports/device_FHA_06_129010_1_linkid_382420.png" width="100%"></a><br><sub>129010 dir1 (link 382420)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_129010_5_linkid_318055.png"><img src="evaluation/device_reports/device_FHA_06_129010_5_linkid_318055.png" width="100%"></a><br><sub>129010 dir5 (link 318055)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_129050_1_linkid_273145.png"><img src="evaluation/device_reports/device_FHA_06_129050_1_linkid_273145.png" width="100%"></a><br><sub>129050 dir1 (link 273145)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_06_129050_5_linkid_661734.png"><img src="evaluation/device_reports/device_FHA_06_129050_5_linkid_661734.png" width="100%"></a><br><sub>129050 dir5 (link 661734)</sub></td>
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
