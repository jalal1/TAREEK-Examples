# Twin Cities, MN-WI experiment — 2026-12-09

A Tareek run for Twin Cities, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. The Twin Cities keep the knobs of their example, **1.15**. The total is **0.878** with a sample of 10% (the example at 15% gave 0.878 too).

The example [twincities-20261130](../twincities-20261130/) is the run of the same region before the
campaign (15% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `tc_p10_k115_10iter`
- **Region:** 15 counties — Minnesota: Anoka, Carver, Chisago, Dakota, Hennepin, Isanti, Le Sueur, Mille Lacs, Ramsey, Scott, Sherburne, Washington, Wright; Wisconsin: Pierce, St. Croix
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~1 h 30 min total (plans 16 min, MATSim 39 min, evaluation 20 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [twincities-20261130](../twincities-20261130/) | This run |
|---|---:|---:|
| Sample | 15% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 563,574 | 375,519 |
| Count total (sim/obs) | 0.878 | **0.878** |
| Per-station ratio CV | 0.286 | 0.270 |
| Correlation | 0.935 | 0.939 |
| Trips per person (NHTS ratio) | 1.031 | 1.032 |

The two runs differ only in the campaign settings: the sample (15% to 10%), the threads and heap, the MATSim release (2025 to 2026) and the GTFS feed age. The level is the same and the spread is a little smaller.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/twincities-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/twincities-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `twincities-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.05, rail 0.01 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | Metro Transit, Minnesota Valley Transit Authority, St. Cloud Metropolitan Transit and smaller feeds | Mobility Database |
| Shops, schools and other places | from the Minnesota and Wisconsin OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

33,968 agents (9.0% of all agents) cross the region boundary: 17,194 visitors, 14,522
residents who go out and come back, and 2,252 through cars. The level comes from the
HPMS car volume at the boundary stations (325,847 car crossings per weekday, against
235,741 from NextGen: ×1.38).

### Trucks

48,961 truck trips: 3,048 inbound, 2,614 outbound, 650 through and 42,649 internal.
Trucks are 14.3% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/twincities-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/twincities-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_events.xml.gz?download=true) | 1.2 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_network.xml.gz?download=true) | 22.5 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_transitSchedule.xml.gz?download=true) | 2.9 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/counts.xml?download=true) | 123 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_plans.xml.gz?download=true) | 354.2 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_persons.csv.gz?download=true) | 7.4 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_trips.csv.gz?download=true) | 35.6 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_legs.csv.gz?download=true) | 31.6 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/output_transitVehicles.xml.gz?download=true) | 21 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/twincities-20261209/10.linkstats.txt.gz?download=true) | 49.5 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "twincities-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/twincities-20261209/config_used.json config/twincities.json
python run_experiment.py --config config/twincities.json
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
makes them again from the config. The first run downloads the Minnesota and Wisconsin OSM extract,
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
- [`experiment_20261209_180640.log`](experiment_20261209_180640.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (15 counties) | 3,689,612 |
| Agents simulated | 375,519 (107,063 work · 185,527 non-work · 33,968 outside · 48,961 trucks) |
| Stuck agents | 438 (0.1%) |
| Network | 276,141 nodes · 636,220 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 69.3% · ride 20.9% · school bus 6.6% · walk 1.6% · pt 1.6% |

---

## Headline results

Simulated against observed link volumes at **136 directional counts** (68 count sites,
3,264 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.878** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.851 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.270 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.939 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 29.4% | > 85% | CHECK |
| MAE / RMSE | 371 / 555 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.36 |
| Morning | 4–9 | 0.91 |
| Midday | 10–17 | 0.89 |
| Evening | 18–23 | 0.85 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 15.3 | 13.7 | 1.11 |
| Median trip length (km) | 9.0 | 6.9 | 1.30 |
| Car share (driver) | 69.7% | 64.1% | +5.6 pp |
| Ride share (passenger) | 20.9% | 23.3% | -2.4 pp |
| Transit share | 1.1% | 1.5% | -0.4 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 15 of the 136 counts are above 1.1, 39 are between 0.9 and 1.1, and 82 are below 0.9.
  The middle 80% of the counts are between 0.56 and 1.11.
- The lowest counts: `460 dir7` (0.02), `460 dir3` (0.05), `407 dir7` (0.38), `45 dir3` (0.39). The highest: `11202 dir7` (1.45), `42507 dir3` (1.38), `11205 dir3` (1.35).
- **The night is low (0.36)**, as in all regions, and the evening (0.85) is a little below the day.
- The household survey of the region (TBI 2023) is in the config with weight 0, so demand comes from NHTS 2022 alone, as in the example of 2026-11-30. The demand check therefore compares against NHTS.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/twincities-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000040_1_linkid_183265.png"><img src="evaluation/device_reports/device_FHA_27_000040_1_linkid_183265.png" width="100%"></a><br><sub>40 dir1 (link 183265)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000040_5_linkid_350844.png"><img src="evaluation/device_reports/device_FHA_27_000040_5_linkid_350844.png" width="100%"></a><br><sub>40 dir5 (link 350844)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000042_1_linkid_384876.png"><img src="evaluation/device_reports/device_FHA_27_000042_1_linkid_384876.png" width="100%"></a><br><sub>42 dir1 (link 384876)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000042_5_linkid_595597.png"><img src="evaluation/device_reports/device_FHA_27_000042_5_linkid_595597.png" width="100%"></a><br><sub>42 dir5 (link 595597)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000045_3_linkid_298968.png"><img src="evaluation/device_reports/device_FHA_27_000045_3_linkid_298968.png" width="100%"></a><br><sub>45 dir3 (link 298968)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000045_7_linkid_225133.png"><img src="evaluation/device_reports/device_FHA_27_000045_7_linkid_225133.png" width="100%"></a><br><sub>45 dir7 (link 225133)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000200_1_linkid_426026.png"><img src="evaluation/device_reports/device_FHA_27_000200_1_linkid_426026.png" width="100%"></a><br><sub>200 dir1 (link 426026)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000200_5_linkid_230798.png"><img src="evaluation/device_reports/device_FHA_27_000200_5_linkid_230798.png" width="100%"></a><br><sub>200 dir5 (link 230798)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000204_1_linkid_449443.png"><img src="evaluation/device_reports/device_FHA_27_000204_1_linkid_449443.png" width="100%"></a><br><sub>204 dir1 (link 449443)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000204_5_linkid_570272.png"><img src="evaluation/device_reports/device_FHA_27_000204_5_linkid_570272.png" width="100%"></a><br><sub>204 dir5 (link 570272)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000301_3_linkid_230897.png"><img src="evaluation/device_reports/device_FHA_27_000301_3_linkid_230897.png" width="100%"></a><br><sub>301 dir3 (link 230897)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000301_7_linkid_162706.png"><img src="evaluation/device_reports/device_FHA_27_000301_7_linkid_162706.png" width="100%"></a><br><sub>301 dir7 (link 162706)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000303_1_linkid_18120.png"><img src="evaluation/device_reports/device_FHA_27_000303_1_linkid_18120.png" width="100%"></a><br><sub>303 dir1 (link 18120)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000303_5_linkid_132750.png"><img src="evaluation/device_reports/device_FHA_27_000303_5_linkid_132750.png" width="100%"></a><br><sub>303 dir5 (link 132750)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000315_1_linkid_99766.png"><img src="evaluation/device_reports/device_FHA_27_000315_1_linkid_99766.png" width="100%"></a><br><sub>315 dir1 (link 99766)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000315_5_linkid_100648.png"><img src="evaluation/device_reports/device_FHA_27_000315_5_linkid_100648.png" width="100%"></a><br><sub>315 dir5 (link 100648)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000329_1_linkid_279063.png"><img src="evaluation/device_reports/device_FHA_27_000329_1_linkid_279063.png" width="100%"></a><br><sub>329 dir1 (link 279063)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000329_5_linkid_381965.png"><img src="evaluation/device_reports/device_FHA_27_000329_5_linkid_381965.png" width="100%"></a><br><sub>329 dir5 (link 381965)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000341_1_linkid_277637.png"><img src="evaluation/device_reports/device_FHA_27_000341_1_linkid_277637.png" width="100%"></a><br><sub>341 dir1 (link 277637)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000341_5_linkid_277634.png"><img src="evaluation/device_reports/device_FHA_27_000341_5_linkid_277634.png" width="100%"></a><br><sub>341 dir5 (link 277634)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000342_3_linkid_155249.png"><img src="evaluation/device_reports/device_FHA_27_000342_3_linkid_155249.png" width="100%"></a><br><sub>342 dir3 (link 155249)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000342_7_linkid_94343.png"><img src="evaluation/device_reports/device_FHA_27_000342_7_linkid_94343.png" width="100%"></a><br><sub>342 dir7 (link 94343)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000352_3_linkid_505319.png"><img src="evaluation/device_reports/device_FHA_27_000352_3_linkid_505319.png" width="100%"></a><br><sub>352 dir3 (link 505319)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000352_7_linkid_202383.png"><img src="evaluation/device_reports/device_FHA_27_000352_7_linkid_202383.png" width="100%"></a><br><sub>352 dir7 (link 202383)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000382_1_linkid_279806.png"><img src="evaluation/device_reports/device_FHA_27_000382_1_linkid_279806.png" width="100%"></a><br><sub>382 dir1 (link 279806)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000382_5_linkid_601137.png"><img src="evaluation/device_reports/device_FHA_27_000382_5_linkid_601137.png" width="100%"></a><br><sub>382 dir5 (link 601137)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000388_1_linkid_3882.png"><img src="evaluation/device_reports/device_FHA_27_000388_1_linkid_3882.png" width="100%"></a><br><sub>388 dir1 (link 3882)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000388_5_linkid_3883.png"><img src="evaluation/device_reports/device_FHA_27_000388_5_linkid_3883.png" width="100%"></a><br><sub>388 dir5 (link 3883)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000407_3_linkid_573450.png"><img src="evaluation/device_reports/device_FHA_27_000407_3_linkid_573450.png" width="100%"></a><br><sub>407 dir3 (link 573450)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000407_7_linkid_573449.png"><img src="evaluation/device_reports/device_FHA_27_000407_7_linkid_573449.png" width="100%"></a><br><sub>407 dir7 (link 573449)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000410_1_linkid_241842.png"><img src="evaluation/device_reports/device_FHA_27_000410_1_linkid_241842.png" width="100%"></a><br><sub>410 dir1 (link 241842)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000410_5_linkid_241843.png"><img src="evaluation/device_reports/device_FHA_27_000410_5_linkid_241843.png" width="100%"></a><br><sub>410 dir5 (link 241843)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000458_3_linkid_305885.png"><img src="evaluation/device_reports/device_FHA_27_000458_3_linkid_305885.png" width="100%"></a><br><sub>458 dir3 (link 305885)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000458_7_linkid_305884.png"><img src="evaluation/device_reports/device_FHA_27_000458_7_linkid_305884.png" width="100%"></a><br><sub>458 dir7 (link 305884)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000460_3_linkid_615423.png"><img src="evaluation/device_reports/device_FHA_27_000460_3_linkid_615423.png" width="100%"></a><br><sub>460 dir3 (link 615423)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000460_7_linkid_615424.png"><img src="evaluation/device_reports/device_FHA_27_000460_7_linkid_615424.png" width="100%"></a><br><sub>460 dir7 (link 615424)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000464_3_linkid_334967.png"><img src="evaluation/device_reports/device_FHA_27_000464_3_linkid_334967.png" width="100%"></a><br><sub>464 dir3 (link 334967)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000464_7_linkid_209550.png"><img src="evaluation/device_reports/device_FHA_27_000464_7_linkid_209550.png" width="100%"></a><br><sub>464 dir7 (link 209550)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000876_1_linkid_183302.png"><img src="evaluation/device_reports/device_FHA_27_000876_1_linkid_183302.png" width="100%"></a><br><sub>876 dir1 (link 183302)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_000876_5_linkid_183309.png"><img src="evaluation/device_reports/device_FHA_27_000876_5_linkid_183309.png" width="100%"></a><br><sub>876 dir5 (link 183309)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_006461_3_linkid_216921.png"><img src="evaluation/device_reports/device_FHA_27_006461_3_linkid_216921.png" width="100%"></a><br><sub>6461 dir3 (link 216921)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_006461_7_linkid_438999.png"><img src="evaluation/device_reports/device_FHA_27_006461_7_linkid_438999.png" width="100%"></a><br><sub>6461 dir7 (link 438999)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_009110_1_linkid_86947.png"><img src="evaluation/device_reports/device_FHA_27_009110_1_linkid_86947.png" width="100%"></a><br><sub>9110 dir1 (link 86947)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_009110_5_linkid_86958.png"><img src="evaluation/device_reports/device_FHA_27_009110_5_linkid_86958.png" width="100%"></a><br><sub>9110 dir5 (link 86958)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_009556_3_linkid_273688.png"><img src="evaluation/device_reports/device_FHA_27_009556_3_linkid_273688.png" width="100%"></a><br><sub>9556 dir3 (link 273688)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_009556_7_linkid_273689.png"><img src="evaluation/device_reports/device_FHA_27_009556_7_linkid_273689.png" width="100%"></a><br><sub>9556 dir7 (link 273689)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010069_1_linkid_616023.png"><img src="evaluation/device_reports/device_FHA_27_010069_1_linkid_616023.png" width="100%"></a><br><sub>10069 dir1 (link 616023)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010069_5_linkid_267515.png"><img src="evaluation/device_reports/device_FHA_27_010069_5_linkid_267515.png" width="100%"></a><br><sub>10069 dir5 (link 267515)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010205_1_linkid_601160.png"><img src="evaluation/device_reports/device_FHA_27_010205_1_linkid_601160.png" width="100%"></a><br><sub>10205 dir1 (link 601160)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010205_5_linkid_418858.png"><img src="evaluation/device_reports/device_FHA_27_010205_5_linkid_418858.png" width="100%"></a><br><sub>10205 dir5 (link 418858)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010206_3_linkid_331001.png"><img src="evaluation/device_reports/device_FHA_27_010206_3_linkid_331001.png" width="100%"></a><br><sub>10206 dir3 (link 331001)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010206_7_linkid_613184.png"><img src="evaluation/device_reports/device_FHA_27_010206_7_linkid_613184.png" width="100%"></a><br><sub>10206 dir7 (link 613184)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010225_3_linkid_297376.png"><img src="evaluation/device_reports/device_FHA_27_010225_3_linkid_297376.png" width="100%"></a><br><sub>10225 dir3 (link 297376)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010225_7_linkid_118544.png"><img src="evaluation/device_reports/device_FHA_27_010225_7_linkid_118544.png" width="100%"></a><br><sub>10225 dir7 (link 118544)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010310_1_linkid_2872.png"><img src="evaluation/device_reports/device_FHA_27_010310_1_linkid_2872.png" width="100%"></a><br><sub>10310 dir1 (link 2872)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010310_5_linkid_2225.png"><img src="evaluation/device_reports/device_FHA_27_010310_5_linkid_2225.png" width="100%"></a><br><sub>10310 dir5 (link 2225)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010338_1_linkid_63207.png"><img src="evaluation/device_reports/device_FHA_27_010338_1_linkid_63207.png" width="100%"></a><br><sub>10338 dir1 (link 63207)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010338_5_linkid_560915.png"><img src="evaluation/device_reports/device_FHA_27_010338_5_linkid_560915.png" width="100%"></a><br><sub>10338 dir5 (link 560915)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010390_1_linkid_616521.png"><img src="evaluation/device_reports/device_FHA_27_010390_1_linkid_616521.png" width="100%"></a><br><sub>10390 dir1 (link 616521)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010390_5_linkid_397204.png"><img src="evaluation/device_reports/device_FHA_27_010390_5_linkid_397204.png" width="100%"></a><br><sub>10390 dir5 (link 397204)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010398_3_linkid_389891.png"><img src="evaluation/device_reports/device_FHA_27_010398_3_linkid_389891.png" width="100%"></a><br><sub>10398 dir3 (link 389891)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010398_7_linkid_256564.png"><img src="evaluation/device_reports/device_FHA_27_010398_7_linkid_256564.png" width="100%"></a><br><sub>10398 dir7 (link 256564)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010454_1_linkid_112768.png"><img src="evaluation/device_reports/device_FHA_27_010454_1_linkid_112768.png" width="100%"></a><br><sub>10454 dir1 (link 112768)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010454_5_linkid_529043.png"><img src="evaluation/device_reports/device_FHA_27_010454_5_linkid_529043.png" width="100%"></a><br><sub>10454 dir5 (link 529043)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010730_1_linkid_133075.png"><img src="evaluation/device_reports/device_FHA_27_010730_1_linkid_133075.png" width="100%"></a><br><sub>10730 dir1 (link 133075)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010730_5_linkid_192643.png"><img src="evaluation/device_reports/device_FHA_27_010730_5_linkid_192643.png" width="100%"></a><br><sub>10730 dir5 (link 192643)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010794_3_linkid_553222.png"><img src="evaluation/device_reports/device_FHA_27_010794_3_linkid_553222.png" width="100%"></a><br><sub>10794 dir3 (link 553222)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010794_7_linkid_96972.png"><img src="evaluation/device_reports/device_FHA_27_010794_7_linkid_96972.png" width="100%"></a><br><sub>10794 dir7 (link 96972)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010800_3_linkid_560822.png"><img src="evaluation/device_reports/device_FHA_27_010800_3_linkid_560822.png" width="100%"></a><br><sub>10800 dir3 (link 560822)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010800_7_linkid_363641.png"><img src="evaluation/device_reports/device_FHA_27_010800_7_linkid_363641.png" width="100%"></a><br><sub>10800 dir7 (link 363641)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010808_1_linkid_24616.png"><img src="evaluation/device_reports/device_FHA_27_010808_1_linkid_24616.png" width="100%"></a><br><sub>10808 dir1 (link 24616)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010808_5_linkid_221467.png"><img src="evaluation/device_reports/device_FHA_27_010808_5_linkid_221467.png" width="100%"></a><br><sub>10808 dir5 (link 221467)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010830_1_linkid_50755.png"><img src="evaluation/device_reports/device_FHA_27_010830_1_linkid_50755.png" width="100%"></a><br><sub>10830 dir1 (link 50755)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010830_5_linkid_595594.png"><img src="evaluation/device_reports/device_FHA_27_010830_5_linkid_595594.png" width="100%"></a><br><sub>10830 dir5 (link 595594)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010840_3_linkid_443713.png"><img src="evaluation/device_reports/device_FHA_27_010840_3_linkid_443713.png" width="100%"></a><br><sub>10840 dir3 (link 443713)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010840_7_linkid_557805.png"><img src="evaluation/device_reports/device_FHA_27_010840_7_linkid_557805.png" width="100%"></a><br><sub>10840 dir7 (link 557805)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010899_3_linkid_39168.png"><img src="evaluation/device_reports/device_FHA_27_010899_3_linkid_39168.png" width="100%"></a><br><sub>10899 dir3 (link 39168)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010899_7_linkid_620177.png"><img src="evaluation/device_reports/device_FHA_27_010899_7_linkid_620177.png" width="100%"></a><br><sub>10899 dir7 (link 620177)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010919_3_linkid_346960.png"><img src="evaluation/device_reports/device_FHA_27_010919_3_linkid_346960.png" width="100%"></a><br><sub>10919 dir3 (link 346960)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_010919_7_linkid_458289.png"><img src="evaluation/device_reports/device_FHA_27_010919_7_linkid_458289.png" width="100%"></a><br><sub>10919 dir7 (link 458289)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011191_3_linkid_106635.png"><img src="evaluation/device_reports/device_FHA_27_011191_3_linkid_106635.png" width="100%"></a><br><sub>11191 dir3 (link 106635)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011191_7_linkid_463621.png"><img src="evaluation/device_reports/device_FHA_27_011191_7_linkid_463621.png" width="100%"></a><br><sub>11191 dir7 (link 463621)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011196_3_linkid_325306.png"><img src="evaluation/device_reports/device_FHA_27_011196_3_linkid_325306.png" width="100%"></a><br><sub>11196 dir3 (link 325306)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011196_7_linkid_603939.png"><img src="evaluation/device_reports/device_FHA_27_011196_7_linkid_603939.png" width="100%"></a><br><sub>11196 dir7 (link 603939)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011202_3_linkid_595016.png"><img src="evaluation/device_reports/device_FHA_27_011202_3_linkid_595016.png" width="100%"></a><br><sub>11202 dir3 (link 595016)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011202_7_linkid_80751.png"><img src="evaluation/device_reports/device_FHA_27_011202_7_linkid_80751.png" width="100%"></a><br><sub>11202 dir7 (link 80751)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011205_3_linkid_114022.png"><img src="evaluation/device_reports/device_FHA_27_011205_3_linkid_114022.png" width="100%"></a><br><sub>11205 dir3 (link 114022)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011205_7_linkid_304624.png"><img src="evaluation/device_reports/device_FHA_27_011205_7_linkid_304624.png" width="100%"></a><br><sub>11205 dir7 (link 304624)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011228_1_linkid_124719.png"><img src="evaluation/device_reports/device_FHA_27_011228_1_linkid_124719.png" width="100%"></a><br><sub>11228 dir1 (link 124719)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011228_5_linkid_120543.png"><img src="evaluation/device_reports/device_FHA_27_011228_5_linkid_120543.png" width="100%"></a><br><sub>11228 dir5 (link 120543)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011236_3_linkid_441455.png"><img src="evaluation/device_reports/device_FHA_27_011236_3_linkid_441455.png" width="100%"></a><br><sub>11236 dir3 (link 441455)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011236_7_linkid_117433.png"><img src="evaluation/device_reports/device_FHA_27_011236_7_linkid_117433.png" width="100%"></a><br><sub>11236 dir7 (link 117433)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011238_3_linkid_501898.png"><img src="evaluation/device_reports/device_FHA_27_011238_3_linkid_501898.png" width="100%"></a><br><sub>11238 dir3 (link 501898)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011238_7_linkid_458183.png"><img src="evaluation/device_reports/device_FHA_27_011238_7_linkid_458183.png" width="100%"></a><br><sub>11238 dir7 (link 458183)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011273_1_linkid_457837.png"><img src="evaluation/device_reports/device_FHA_27_011273_1_linkid_457837.png" width="100%"></a><br><sub>11273 dir1 (link 457837)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011273_5_linkid_527132.png"><img src="evaluation/device_reports/device_FHA_27_011273_5_linkid_527132.png" width="100%"></a><br><sub>11273 dir5 (link 527132)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011280_1_linkid_24580.png"><img src="evaluation/device_reports/device_FHA_27_011280_1_linkid_24580.png" width="100%"></a><br><sub>11280 dir1 (link 24580)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011280_5_linkid_58875.png"><img src="evaluation/device_reports/device_FHA_27_011280_5_linkid_58875.png" width="100%"></a><br><sub>11280 dir5 (link 58875)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011283_3_linkid_102956.png"><img src="evaluation/device_reports/device_FHA_27_011283_3_linkid_102956.png" width="100%"></a><br><sub>11283 dir3 (link 102956)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011283_7_linkid_500467.png"><img src="evaluation/device_reports/device_FHA_27_011283_7_linkid_500467.png" width="100%"></a><br><sub>11283 dir7 (link 500467)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011338_3_linkid_303952.png"><img src="evaluation/device_reports/device_FHA_27_011338_3_linkid_303952.png" width="100%"></a><br><sub>11338 dir3 (link 303952)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011338_7_linkid_331287.png"><img src="evaluation/device_reports/device_FHA_27_011338_7_linkid_331287.png" width="100%"></a><br><sub>11338 dir7 (link 331287)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011464_1_linkid_605591.png"><img src="evaluation/device_reports/device_FHA_27_011464_1_linkid_605591.png" width="100%"></a><br><sub>11464 dir1 (link 605591)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011464_5_linkid_92471.png"><img src="evaluation/device_reports/device_FHA_27_011464_5_linkid_92471.png" width="100%"></a><br><sub>11464 dir5 (link 92471)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011510_1_linkid_21307.png"><img src="evaluation/device_reports/device_FHA_27_011510_1_linkid_21307.png" width="100%"></a><br><sub>11510 dir1 (link 21307)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011510_5_linkid_331807.png"><img src="evaluation/device_reports/device_FHA_27_011510_5_linkid_331807.png" width="100%"></a><br><sub>11510 dir5 (link 331807)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011516_1_linkid_397091.png"><img src="evaluation/device_reports/device_FHA_27_011516_1_linkid_397091.png" width="100%"></a><br><sub>11516 dir1 (link 397091)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011516_5_linkid_558831.png"><img src="evaluation/device_reports/device_FHA_27_011516_5_linkid_558831.png" width="100%"></a><br><sub>11516 dir5 (link 558831)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011517_1_linkid_466434.png"><img src="evaluation/device_reports/device_FHA_27_011517_1_linkid_466434.png" width="100%"></a><br><sub>11517 dir1 (link 466434)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011517_5_linkid_109829.png"><img src="evaluation/device_reports/device_FHA_27_011517_5_linkid_109829.png" width="100%"></a><br><sub>11517 dir5 (link 109829)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011726_3_linkid_460281.png"><img src="evaluation/device_reports/device_FHA_27_011726_3_linkid_460281.png" width="100%"></a><br><sub>11726 dir3 (link 460281)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011726_7_linkid_460280.png"><img src="evaluation/device_reports/device_FHA_27_011726_7_linkid_460280.png" width="100%"></a><br><sub>11726 dir7 (link 460280)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011747_3_linkid_194060.png"><img src="evaluation/device_reports/device_FHA_27_011747_3_linkid_194060.png" width="100%"></a><br><sub>11747 dir3 (link 194060)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011747_7_linkid_592946.png"><img src="evaluation/device_reports/device_FHA_27_011747_7_linkid_592946.png" width="100%"></a><br><sub>11747 dir7 (link 592946)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011749_3_linkid_274038.png"><img src="evaluation/device_reports/device_FHA_27_011749_3_linkid_274038.png" width="100%"></a><br><sub>11749 dir3 (link 274038)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011749_7_linkid_274086.png"><img src="evaluation/device_reports/device_FHA_27_011749_7_linkid_274086.png" width="100%"></a><br><sub>11749 dir7 (link 274086)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011759_1_linkid_149804.png"><img src="evaluation/device_reports/device_FHA_27_011759_1_linkid_149804.png" width="100%"></a><br><sub>11759 dir1 (link 149804)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_011759_5_linkid_184969.png"><img src="evaluation/device_reports/device_FHA_27_011759_5_linkid_184969.png" width="100%"></a><br><sub>11759 dir5 (link 184969)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_042507_3_linkid_481141.png"><img src="evaluation/device_reports/device_FHA_27_042507_3_linkid_481141.png" width="100%"></a><br><sub>42507 dir3 (link 481141)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_27_042507_7_linkid_480537.png"><img src="evaluation/device_reports/device_FHA_27_042507_7_linkid_480537.png" width="100%"></a><br><sub>42507 dir7 (link 480537)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_470102_3_linkid_635880.png"><img src="evaluation/device_reports/device_FHA_55_470102_3_linkid_635880.png" width="100%"></a><br><sub>470102 dir3 (link 635880)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_470102_7_linkid_635881.png"><img src="evaluation/device_reports/device_FHA_55_470102_7_linkid_635881.png" width="100%"></a><br><sub>470102 dir7 (link 635881)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550002_3_linkid_437236.png"><img src="evaluation/device_reports/device_FHA_55_550002_3_linkid_437236.png" width="100%"></a><br><sub>550002 dir3 (link 437236)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550002_7_linkid_326038.png"><img src="evaluation/device_reports/device_FHA_55_550002_7_linkid_326038.png" width="100%"></a><br><sub>550002 dir7 (link 326038)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550006_3_linkid_601842.png"><img src="evaluation/device_reports/device_FHA_55_550006_3_linkid_601842.png" width="100%"></a><br><sub>550006 dir3 (link 601842)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550006_7_linkid_137592.png"><img src="evaluation/device_reports/device_FHA_55_550006_7_linkid_137592.png" width="100%"></a><br><sub>550006 dir7 (link 137592)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550008_3_linkid_480452.png"><img src="evaluation/device_reports/device_FHA_55_550008_3_linkid_480452.png" width="100%"></a><br><sub>550008 dir3 (link 480452)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550008_7_linkid_480451.png"><img src="evaluation/device_reports/device_FHA_55_550008_7_linkid_480451.png" width="100%"></a><br><sub>550008 dir7 (link 480451)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550153_3_linkid_266598.png"><img src="evaluation/device_reports/device_FHA_55_550153_3_linkid_266598.png" width="100%"></a><br><sub>550153 dir3 (link 266598)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550153_7_linkid_506892.png"><img src="evaluation/device_reports/device_FHA_55_550153_7_linkid_506892.png" width="100%"></a><br><sub>550153 dir7 (link 506892)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550154_3_linkid_315440.png"><img src="evaluation/device_reports/device_FHA_55_550154_3_linkid_315440.png" width="100%"></a><br><sub>550154 dir3 (link 315440)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550154_7_linkid_425888.png"><img src="evaluation/device_reports/device_FHA_55_550154_7_linkid_425888.png" width="100%"></a><br><sub>550154 dir7 (link 425888)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550216_1_linkid_220380.png"><img src="evaluation/device_reports/device_FHA_55_550216_1_linkid_220380.png" width="100%"></a><br><sub>550216 dir1 (link 220380)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550216_5_linkid_450419.png"><img src="evaluation/device_reports/device_FHA_55_550216_5_linkid_450419.png" width="100%"></a><br><sub>550216 dir5 (link 450419)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550880_1_linkid_103381.png"><img src="evaluation/device_reports/device_FHA_55_550880_1_linkid_103381.png" width="100%"></a><br><sub>550880 dir1 (link 103381)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_55_550880_5_linkid_629789.png"><img src="evaluation/device_reports/device_FHA_55_550880_5_linkid_629789.png" width="100%"></a><br><sub>550880 dir5 (link 629789)</sub></td>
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
