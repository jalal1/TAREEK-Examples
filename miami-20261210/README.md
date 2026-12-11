# Miami, FL experiment — 2026-12-10

A Tareek run for Miami, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Miami uses the default knobs, **1.15**, and needs no tuning: the total is **0.915** in its first run.

This region is new in the campaign: there is no example of it from before.

- **Experiment ID:** `mia_p10_k115_10iter`
- **Region:** 3 Florida counties — Miami-Dade (`12086`), Broward (`12011`), Palm Beach (`12099`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~2 h 11 min total (plans 19 min, MATSim 1 h 17 min, evaluation 19 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/miami-20261210/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/miami-20261210/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `miami-20261210/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.023, rail 0.006 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | Miami-Dade Transit (bus, Metrorail, Metromover), Broward County Transit, Palm Tran, Tri-Rail, Brightline, Miami Beach and Miami Gardens trolleys | Mobility Database |
| Shops, schools and other places | from the Florida OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

25,980 agents (4.3% of all agents) cross the region boundary: 14,015 visitors, 11,915
residents who go out and come back, and 50 through cars. The level comes from the
HPMS car volume at the boundary stations (265,935 car crossings per weekday, against
107,643 from NextGen: ×2.47).

### Trucks

104,760 truck trips: 2,091 inbound, 1,983 outbound, 432 through and 100,254 internal.
Trucks are 17.4% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/miami-20261210`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/miami-20261210). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_events.xml.gz?download=true) | 2.3 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_network.xml.gz?download=true) | 22.0 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_transitSchedule.xml.gz?download=true) | 8.0 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/counts.xml?download=true) | 58 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_plans.xml.gz?download=true) | 711.5 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_persons.csv.gz?download=true) | 11.9 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_trips.csv.gz?download=true) | 57.6 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_legs.csv.gz?download=true) | 52.9 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/output_transitVehicles.xml.gz?download=true) | 34 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/miami-20261210/10.linkstats.txt.gz?download=true) | 46.2 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "miami-20261210/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/miami-20261210/config_used.json config/miami.json
python run_experiment.py --config config/miami.json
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
makes them again from the config. The first run downloads the Florida OSM extract,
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
- [`experiment_20261210_225943.log`](experiment_20261210_225943.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 6,141,229 |
| Agents simulated | 602,634 (148,223 work · 323,671 non-work · 25,980 outside · 104,760 trucks) |
| Stuck agents | 1,083 (0.2%) |
| Network | 264,885 nodes · 591,216 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 69.5% · ride 21.5% · school bus 6.1% · walk 1.4% · pt 1.6% |

---

## Headline results

Simulated against observed link volumes at **64 directional counts** (34 count sites,
1,536 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.915** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 0.914 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.404 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.865 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 21.4% | > 85% | CHECK |
| MAE / RMSE | 585 / 877 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.24 |
| Morning | 4–9 | 0.89 |
| Midday | 10–17 | 0.96 |
| Evening | 18–23 | 0.92 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 13.8 | 13.7 | 1.01 |
| Median trip length (km) | 8.4 | 6.9 | 1.21 |
| Car share (driver) | 69.3% | 64.1% | +5.2 pp |
| Ride share (passenger) | 21.5% | 23.3% | -1.8 pp |
| Transit share | 1.6% | 1.5% | +0.1 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 18 of the 64 counts are above 1.1, 15 are between 0.9 and 1.1, and 31 are below 0.9.
  The middle 80% of the counts are between 0.45 and 1.34.
- The lowest counts: `930010 dir1` (0.21), `930099 dir1` (0.30), `930099 dir5` (0.35), `930010 dir5` (0.38). The highest: `870178 dir5` (1.93), `870178 dir1` (1.88), `870193 dir3` (1.75).
- **The night is low (0.24)**, as in all regions, and the morning (0.89) is a little below the midday (0.96) and the evening (0.92).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/miami-20261210/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860214_3_linkid_208470.png"><img src="evaluation/device_reports/device_FHA_12_860214_3_linkid_208470.png" width="100%"></a><br><sub>860214 dir3 (link 208470)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860214_7_linkid_208474.png"><img src="evaluation/device_reports/device_FHA_12_860214_7_linkid_208474.png" width="100%"></a><br><sub>860214 dir7 (link 208474)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860255_3_linkid_270549.png"><img src="evaluation/device_reports/device_FHA_12_860255_3_linkid_270549.png" width="100%"></a><br><sub>860255 dir3 (link 270549)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860255_7_linkid_425076.png"><img src="evaluation/device_reports/device_FHA_12_860255_7_linkid_425076.png" width="100%"></a><br><sub>860255 dir7 (link 425076)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860256_3_linkid_442159.png"><img src="evaluation/device_reports/device_FHA_12_860256_3_linkid_442159.png" width="100%"></a><br><sub>860256 dir3 (link 442159)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860256_7_linkid_564914.png"><img src="evaluation/device_reports/device_FHA_12_860256_7_linkid_564914.png" width="100%"></a><br><sub>860256 dir7 (link 564914)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860331_1_linkid_238884.png"><img src="evaluation/device_reports/device_FHA_12_860331_1_linkid_238884.png" width="100%"></a><br><sub>860331 dir1 (link 238884)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860331_5_linkid_452883.png"><img src="evaluation/device_reports/device_FHA_12_860331_5_linkid_452883.png" width="100%"></a><br><sub>860331 dir5 (link 452883)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860357_1_linkid_54618.png"><img src="evaluation/device_reports/device_FHA_12_860357_1_linkid_54618.png" width="100%"></a><br><sub>860357 dir1 (link 54618)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860357_5_linkid_54616.png"><img src="evaluation/device_reports/device_FHA_12_860357_5_linkid_54616.png" width="100%"></a><br><sub>860357 dir5 (link 54616)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860362_1_linkid_180635.png"><img src="evaluation/device_reports/device_FHA_12_860362_1_linkid_180635.png" width="100%"></a><br><sub>860362 dir1 (link 180635)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860362_5_linkid_171465.png"><img src="evaluation/device_reports/device_FHA_12_860362_5_linkid_171465.png" width="100%"></a><br><sub>860362 dir5 (link 171465)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860380_3_linkid_262960.png"><img src="evaluation/device_reports/device_FHA_12_860380_3_linkid_262960.png" width="100%"></a><br><sub>860380 dir3 (link 262960)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860380_7_linkid_265857.png"><img src="evaluation/device_reports/device_FHA_12_860380_7_linkid_265857.png" width="100%"></a><br><sub>860380 dir7 (link 265857)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860384_3_linkid_381169.png"><img src="evaluation/device_reports/device_FHA_12_860384_3_linkid_381169.png" width="100%"></a><br><sub>860384 dir3 (link 381169)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_860384_7_linkid_547131.png"><img src="evaluation/device_reports/device_FHA_12_860384_7_linkid_547131.png" width="100%"></a><br><sub>860384 dir7 (link 547131)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870031_3_linkid_197562.png"><img src="evaluation/device_reports/device_FHA_12_870031_3_linkid_197562.png" width="100%"></a><br><sub>870031 dir3 (link 197562)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870031_7_linkid_197557.png"><img src="evaluation/device_reports/device_FHA_12_870031_7_linkid_197557.png" width="100%"></a><br><sub>870031 dir7 (link 197557)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870096_1_linkid_108575.png"><img src="evaluation/device_reports/device_FHA_12_870096_1_linkid_108575.png" width="100%"></a><br><sub>870096 dir1 (link 108575)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870096_5_linkid_472409.png"><img src="evaluation/device_reports/device_FHA_12_870096_5_linkid_472409.png" width="100%"></a><br><sub>870096 dir5 (link 472409)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870137_3_linkid_548415.png"><img src="evaluation/device_reports/device_FHA_12_870137_3_linkid_548415.png" width="100%"></a><br><sub>870137 dir3 (link 548415)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870137_7_linkid_18426.png"><img src="evaluation/device_reports/device_FHA_12_870137_7_linkid_18426.png" width="100%"></a><br><sub>870137 dir7 (link 18426)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870178_1_linkid_545262.png"><img src="evaluation/device_reports/device_FHA_12_870178_1_linkid_545262.png" width="100%"></a><br><sub>870178 dir1 (link 545262)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870178_5_linkid_545263.png"><img src="evaluation/device_reports/device_FHA_12_870178_5_linkid_545263.png" width="100%"></a><br><sub>870178 dir5 (link 545263)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870193_3_linkid_376414.png"><img src="evaluation/device_reports/device_FHA_12_870193_3_linkid_376414.png" width="100%"></a><br><sub>870193 dir3 (link 376414)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870193_7_linkid_542334.png"><img src="evaluation/device_reports/device_FHA_12_870193_7_linkid_542334.png" width="100%"></a><br><sub>870193 dir7 (link 542334)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870258_1_linkid_148807.png"><img src="evaluation/device_reports/device_FHA_12_870258_1_linkid_148807.png" width="100%"></a><br><sub>870258 dir1 (link 148807)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870382_3_linkid_572697.png"><img src="evaluation/device_reports/device_FHA_12_870382_3_linkid_572697.png" width="100%"></a><br><sub>870382 dir3 (link 572697)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870382_7_linkid_191485.png"><img src="evaluation/device_reports/device_FHA_12_870382_7_linkid_191485.png" width="100%"></a><br><sub>870382 dir7 (link 191485)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870383_3_linkid_268115.png"><img src="evaluation/device_reports/device_FHA_12_870383_3_linkid_268115.png" width="100%"></a><br><sub>870383 dir3 (link 268115)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_870383_7_linkid_36777.png"><img src="evaluation/device_reports/device_FHA_12_870383_7_linkid_36777.png" width="100%"></a><br><sub>870383 dir7 (link 36777)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930010_1_linkid_453702.png"><img src="evaluation/device_reports/device_FHA_12_930010_1_linkid_453702.png" width="100%"></a><br><sub>930010 dir1 (link 453702)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930010_5_linkid_568255.png"><img src="evaluation/device_reports/device_FHA_12_930010_5_linkid_568255.png" width="100%"></a><br><sub>930010 dir5 (link 568255)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930087_3_linkid_146228.png"><img src="evaluation/device_reports/device_FHA_12_930087_3_linkid_146228.png" width="100%"></a><br><sub>930087 dir3 (link 146228)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930087_7_linkid_79415.png"><img src="evaluation/device_reports/device_FHA_12_930087_7_linkid_79415.png" width="100%"></a><br><sub>930087 dir7 (link 79415)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930099_1_linkid_536583.png"><img src="evaluation/device_reports/device_FHA_12_930099_1_linkid_536583.png" width="100%"></a><br><sub>930099 dir1 (link 536583)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930099_5_linkid_536584.png"><img src="evaluation/device_reports/device_FHA_12_930099_5_linkid_536584.png" width="100%"></a><br><sub>930099 dir5 (link 536584)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930101_3_linkid_246305.png"><img src="evaluation/device_reports/device_FHA_12_930101_3_linkid_246305.png" width="100%"></a><br><sub>930101 dir3 (link 246305)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930101_7_linkid_429417.png"><img src="evaluation/device_reports/device_FHA_12_930101_7_linkid_429417.png" width="100%"></a><br><sub>930101 dir7 (link 429417)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930140_7_linkid_515852.png"><img src="evaluation/device_reports/device_FHA_12_930140_7_linkid_515852.png" width="100%"></a><br><sub>930140 dir7 (link 515852)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930174_1_linkid_58527.png"><img src="evaluation/device_reports/device_FHA_12_930174_1_linkid_58527.png" width="100%"></a><br><sub>930174 dir1 (link 58527)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930174_5_linkid_42463.png"><img src="evaluation/device_reports/device_FHA_12_930174_5_linkid_42463.png" width="100%"></a><br><sub>930174 dir5 (link 42463)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930198_1_linkid_151758.png"><img src="evaluation/device_reports/device_FHA_12_930198_1_linkid_151758.png" width="100%"></a><br><sub>930198 dir1 (link 151758)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930198_5_linkid_480218.png"><img src="evaluation/device_reports/device_FHA_12_930198_5_linkid_480218.png" width="100%"></a><br><sub>930198 dir5 (link 480218)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_930217_5_linkid_269991.png"><img src="evaluation/device_reports/device_FHA_12_930217_5_linkid_269991.png" width="100%"></a><br><sub>930217 dir5 (link 269991)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_939952_1_linkid_432084.png"><img src="evaluation/device_reports/device_FHA_12_939952_1_linkid_432084.png" width="100%"></a><br><sub>939952 dir1 (link 432084)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_939952_5_linkid_269989.png"><img src="evaluation/device_reports/device_FHA_12_939952_5_linkid_269989.png" width="100%"></a><br><sub>939952 dir5 (link 269989)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_939964_1_linkid_478500.png"><img src="evaluation/device_reports/device_FHA_12_939964_1_linkid_478500.png" width="100%"></a><br><sub>939964 dir1 (link 478500)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_939964_5_linkid_478501.png"><img src="evaluation/device_reports/device_FHA_12_939964_5_linkid_478501.png" width="100%"></a><br><sub>939964 dir5 (link 478501)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970403_1_linkid_351714.png"><img src="evaluation/device_reports/device_FHA_12_970403_1_linkid_351714.png" width="100%"></a><br><sub>970403 dir1 (link 351714)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970403_5_linkid_351554.png"><img src="evaluation/device_reports/device_FHA_12_970403_5_linkid_351554.png" width="100%"></a><br><sub>970403 dir5 (link 351554)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970413_1_linkid_258689.png"><img src="evaluation/device_reports/device_FHA_12_970413_1_linkid_258689.png" width="100%"></a><br><sub>970413 dir1 (link 258689)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970416_1_linkid_569300.png"><img src="evaluation/device_reports/device_FHA_12_970416_1_linkid_569300.png" width="100%"></a><br><sub>970416 dir1 (link 569300)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970416_5_linkid_518735.png"><img src="evaluation/device_reports/device_FHA_12_970416_5_linkid_518735.png" width="100%"></a><br><sub>970416 dir5 (link 518735)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970417_1_linkid_247959.png"><img src="evaluation/device_reports/device_FHA_12_970417_1_linkid_247959.png" width="100%"></a><br><sub>970417 dir1 (link 247959)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970417_5_linkid_544955.png"><img src="evaluation/device_reports/device_FHA_12_970417_5_linkid_544955.png" width="100%"></a><br><sub>970417 dir5 (link 544955)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970430_1_linkid_254282.png"><img src="evaluation/device_reports/device_FHA_12_970430_1_linkid_254282.png" width="100%"></a><br><sub>970430 dir1 (link 254282)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_970430_5_linkid_254290.png"><img src="evaluation/device_reports/device_FHA_12_970430_5_linkid_254290.png" width="100%"></a><br><sub>970430 dir5 (link 254290)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_979933_1_linkid_588218.png"><img src="evaluation/device_reports/device_FHA_12_979933_1_linkid_588218.png" width="100%"></a><br><sub>979933 dir1 (link 588218)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_12_979933_5_linkid_565368.png"><img src="evaluation/device_reports/device_FHA_12_979933_5_linkid_565368.png" width="100%"></a><br><sub>979933 dir5 (link 565368)</sub></td>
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
