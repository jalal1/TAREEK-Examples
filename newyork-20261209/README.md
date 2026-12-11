# New York, NY-NJ experiment — 2026-12-09

A Tareek run for New York, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. New York keeps the knobs of its example, **1.15**. The total is **0.965** with a sample of 10% (the example at 3% gave 1.016).

The example [newyork-20261201](../newyork-20261201/) is the run of the same region before the
campaign (3% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `ny_p10_k115_10iter`
- **Region:** 10 counties — New York (`36061`), Kings (`36047`), Queens (`36081`), Bronx (`36005`), Richmond (`36085`), Westchester (`36119`), Bergen (`34003`), Hudson (`34017`), Essex (`34013`), Union (`34039`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~7 h 33 min total (plans 53 min, MATSim 5 h 53 min, evaluation 27 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [newyork-20261201](../newyork-20261201/) | This run |
|---|---:|---:|
| Sample | 3% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 419,935 | 1,399,721 |
| Count total (sim/obs) | 1.016 | **0.965** |
| Per-station ratio CV | 0.558 | 0.568 |
| Correlation | 0.758 | 0.763 |
| Trips per person (NHTS ratio) | 0.952 | 0.930 |

The two runs differ only in the campaign settings: the sample (3% to 10%), the threads and heap and the GTFS feed age. The total is a little lower (1.016 to 0.965) and the spread is about the same (CV 0.558 to 0.568).

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/newyork-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/newyork-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `newyork-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.09, rail 0.29 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | MTA New York City Transit (subway and bus), NJ Transit, PATH and others | Mobility Database |
| Shops, schools and other places | from the New York and New Jersey OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

353,770 agents (25.3% of all agents) cross the region boundary: 191,574 visitors, 156,017
residents who go out and come back, and 6,179 through cars. The level comes from the
HPMS car volume at the boundary stations (3,526,827 car crossings per weekday, against
1,982,640 from NextGen: ×1.78).

### Trucks

76,980 truck trips: 21,811 inbound, 18,744 outbound, 4,529 through and 31,896 internal.
Trucks are 5.5% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/newyork-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/newyork-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_events.xml.gz?download=true) | 4.6 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_network.xml.gz?download=true) | 27.0 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_transitSchedule.xml.gz?download=true) | 19.4 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/counts.xml?download=true) | 39 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_plans.xml.gz?download=true) | 2.5 GB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_persons.csv.gz?download=true) | 26.4 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_trips.csv.gz?download=true) | 120.8 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_legs.csv.gz?download=true) | 129.1 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/output_transitVehicles.xml.gz?download=true) | 68 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/newyork-20261209/10.linkstats.txt.gz?download=true) | 67.1 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "newyork-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/newyork-20261209/config_used.json config/newyork.json
python run_experiment.py --config config/newyork.json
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
makes them again from the config. The first run downloads the New York and New Jersey OSM extract,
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
- [`experiment_20261210_062324.log`](experiment_20261210_062324.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (10 counties) | 12,946,426 |
| Agents simulated | 1,399,721 (290,376 work · 678,595 non-work · 353,770 outside · 76,980 trucks) |
| Stuck agents | 200,774 (14.3%) |
| Network | 317,553 nodes · 743,158 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 61.0% · ride 19.4% · school bus 5.5% · walk 1.4% · pt 12.7% |

---

## Headline results

Simulated against observed link volumes at **42 directional counts** (29 count sites,
1,008 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.965** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 0.924 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.568 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.763 | > 0.85 | CHECK |
| % hourly counts with GEH < 5 | 16.8% | > 85% | CHECK |
| MAE / RMSE | 828 / 1,093 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.32 |
| Morning | 4–9 | 0.94 |
| Midday | 10–17 | 0.98 |
| Evening | 18–23 | 1.08 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.62 | 2.82 | 0.93 |
| Mean trip length (km) | 11.7 | 13.7 | 0.85 |
| Median trip length (km) | 6.3 | 6.9 | 0.91 |
| Car share (driver) | 53.1% | 64.1% | -11.0 pp |
| Ride share (passenger) | 22.8% | 23.3% | -0.5 pp |
| Transit share | 7.8% | 1.5% | +6.3 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 14 of the 42 counts are above 1.1, 10 are between 0.9 and 1.1, and 18 are below 0.9.
  The middle 80% of the counts are between 0.51 and 1.51.
- The lowest counts: `287 dir5` (0.31), `17B dir1` (0.34), `280 dir7` (0.45), `287 dir1` (0.50). The highest: `598 dir1` (3.15), `598 dir5` (2.83), `S00440 dir5` (2.62).
- **The spread is high (CV 0.568, just below the bar of 0.6), and the correlation is low (0.763)**, as in the example of 2026-12-01 (0.558, 0.758). The counts go both ways: 14 of 42 are above 1.1 and 18 below 0.9, so the total near 1.0 is partly over and under stations cancelling out.
- **The mode split is the probable cause**, as in the example: the model has 53% car-driver and 8% transit trips, while the ACS 2023 commute data of the ten counties gives 44% car and 43% transit. The campaign keeps the transit seeds blended 0.5 with the national survey, the same rule as all regions. Congestion is high (14.3% stuck agents, 10.7% in the example).
- **The evening is high (1.08)** and the night is low (0.32), as in all regions.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/newyork-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000017_5_linkid_315260.png"><img src="evaluation/device_reports/device_FHA_34_000017_5_linkid_315260.png" width="100%"></a><br><sub>17 dir5 (link 315260)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_00003R_3_linkid_33938.png"><img src="evaluation/device_reports/device_FHA_34_00003R_3_linkid_33938.png" width="100%"></a><br><sub>3R dir3 (link 33938)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_00003R_7_linkid_730001.png"><img src="evaluation/device_reports/device_FHA_34_00003R_7_linkid_730001.png" width="100%"></a><br><sub>3R dir7 (link 730001)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000139_3_linkid_7056.png"><img src="evaluation/device_reports/device_FHA_34_000139_3_linkid_7056.png" width="100%"></a><br><sub>139 dir3 (link 7056)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000139_7_linkid_51738.png"><img src="evaluation/device_reports/device_FHA_34_000139_7_linkid_51738.png" width="100%"></a><br><sub>139 dir7 (link 51738)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_00017B_1_linkid_609861.png"><img src="evaluation/device_reports/device_FHA_34_00017B_1_linkid_609861.png" width="100%"></a><br><sub>17B dir1 (link 609861)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_00017B_5_linkid_609882.png"><img src="evaluation/device_reports/device_FHA_34_00017B_5_linkid_609882.png" width="100%"></a><br><sub>17B dir5 (link 609882)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000208_1_linkid_100972.png"><img src="evaluation/device_reports/device_FHA_34_000208_1_linkid_100972.png" width="100%"></a><br><sub>208 dir1 (link 100972)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000208_5_linkid_580109.png"><img src="evaluation/device_reports/device_FHA_34_000208_5_linkid_580109.png" width="100%"></a><br><sub>208 dir5 (link 580109)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_00022C_3_linkid_78074.png"><img src="evaluation/device_reports/device_FHA_34_00022C_3_linkid_78074.png" width="100%"></a><br><sub>22C dir3 (link 78074)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000280_7_linkid_564920.png"><img src="evaluation/device_reports/device_FHA_34_000280_7_linkid_564920.png" width="100%"></a><br><sub>280 dir7 (link 564920)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000287_1_linkid_566410.png"><img src="evaluation/device_reports/device_FHA_34_000287_1_linkid_566410.png" width="100%"></a><br><sub>287 dir1 (link 566410)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_000287_5_linkid_566715.png"><img src="evaluation/device_reports/device_FHA_34_000287_5_linkid_566715.png" width="100%"></a><br><sub>287 dir5 (link 566715)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_0080DL_3_linkid_488795.png"><img src="evaluation/device_reports/device_FHA_34_0080DL_3_linkid_488795.png" width="100%"></a><br><sub>80DL dir3 (link 488795)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_0080DL_7_linkid_253124.png"><img src="evaluation/device_reports/device_FHA_34_0080DL_7_linkid_253124.png" width="100%"></a><br><sub>80DL dir7 (link 253124)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_E02123_3_linkid_714945.png"><img src="evaluation/device_reports/device_FHA_34_E02123_3_linkid_714945.png" width="100%"></a><br><sub>E02123 dir3 (link 714945)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_E03123_3_linkid_262261.png"><img src="evaluation/device_reports/device_FHA_34_E03123_3_linkid_262261.png" width="100%"></a><br><sub>E03123 dir3 (link 262261)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_N00440_1_linkid_730028.png"><img src="evaluation/device_reports/device_FHA_34_N00440_1_linkid_730028.png" width="100%"></a><br><sub>N00440 dir1 (link 730028)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_N02120_1_linkid_172626.png"><img src="evaluation/device_reports/device_FHA_34_N02120_1_linkid_172626.png" width="100%"></a><br><sub>N02120 dir1 (link 172626)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_N02131_1_linkid_18991.png"><img src="evaluation/device_reports/device_FHA_34_N02131_1_linkid_18991.png" width="100%"></a><br><sub>N02131 dir1 (link 18991)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_N03121_1_linkid_370725.png"><img src="evaluation/device_reports/device_FHA_34_N03121_1_linkid_370725.png" width="100%"></a><br><sub>N03121 dir1 (link 370725)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_S00440_5_linkid_494174.png"><img src="evaluation/device_reports/device_FHA_34_S00440_5_linkid_494174.png" width="100%"></a><br><sub>S00440 dir5 (link 494174)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_S02120_5_linkid_559164.png"><img src="evaluation/device_reports/device_FHA_34_S02120_5_linkid_559164.png" width="100%"></a><br><sub>S02120 dir5 (link 559164)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_S02131_5_linkid_480549.png"><img src="evaluation/device_reports/device_FHA_34_S02131_5_linkid_480549.png" width="100%"></a><br><sub>S02131 dir5 (link 480549)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_S03121_5_linkid_370726.png"><img src="evaluation/device_reports/device_FHA_34_S03121_5_linkid_370726.png" width="100%"></a><br><sub>S03121 dir5 (link 370726)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_W02123_7_linkid_714948.png"><img src="evaluation/device_reports/device_FHA_34_W02123_7_linkid_714948.png" width="100%"></a><br><sub>W02123 dir7 (link 714948)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_34_W03123_7_linkid_750933.png"><img src="evaluation/device_reports/device_FHA_34_W03123_7_linkid_750933.png" width="100%"></a><br><sub>W03123 dir7 (link 750933)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000180_1_linkid_541118.png"><img src="evaluation/device_reports/device_FHA_36_000180_1_linkid_541118.png" width="100%"></a><br><sub>180 dir1 (link 541118)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000180_5_linkid_520820.png"><img src="evaluation/device_reports/device_FHA_36_000180_5_linkid_520820.png" width="100%"></a><br><sub>180 dir5 (link 520820)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000191_1_linkid_493574.png"><img src="evaluation/device_reports/device_FHA_36_000191_1_linkid_493574.png" width="100%"></a><br><sub>191 dir1 (link 493574)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000191_5_linkid_359139.png"><img src="evaluation/device_reports/device_FHA_36_000191_5_linkid_359139.png" width="100%"></a><br><sub>191 dir5 (link 359139)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000299_3_linkid_258274.png"><img src="evaluation/device_reports/device_FHA_36_000299_3_linkid_258274.png" width="100%"></a><br><sub>299 dir3 (link 258274)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000299_7_linkid_706213.png"><img src="evaluation/device_reports/device_FHA_36_000299_7_linkid_706213.png" width="100%"></a><br><sub>299 dir7 (link 706213)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000580_3_linkid_300434.png"><img src="evaluation/device_reports/device_FHA_36_000580_3_linkid_300434.png" width="100%"></a><br><sub>580 dir3 (link 300434)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000580_7_linkid_225872.png"><img src="evaluation/device_reports/device_FHA_36_000580_7_linkid_225872.png" width="100%"></a><br><sub>580 dir7 (link 225872)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000581_1_linkid_26932.png"><img src="evaluation/device_reports/device_FHA_36_000581_1_linkid_26932.png" width="100%"></a><br><sub>581 dir1 (link 26932)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000581_5_linkid_476650.png"><img src="evaluation/device_reports/device_FHA_36_000581_5_linkid_476650.png" width="100%"></a><br><sub>581 dir5 (link 476650)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000597_3_linkid_584262.png"><img src="evaluation/device_reports/device_FHA_36_000597_3_linkid_584262.png" width="100%"></a><br><sub>597 dir3 (link 584262)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000598_1_linkid_169791.png"><img src="evaluation/device_reports/device_FHA_36_000598_1_linkid_169791.png" width="100%"></a><br><sub>598 dir1 (link 169791)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000598_5_linkid_332954.png"><img src="evaluation/device_reports/device_FHA_36_000598_5_linkid_332954.png" width="100%"></a><br><sub>598 dir5 (link 332954)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000640_1_linkid_497064.png"><img src="evaluation/device_reports/device_FHA_36_000640_1_linkid_497064.png" width="100%"></a><br><sub>640 dir1 (link 497064)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_36_000640_5_linkid_497071.png"><img src="evaluation/device_reports/device_FHA_36_000640_5_linkid_497071.png" width="100%"></a><br><sub>640 dir5 (link 497071)</sub></td>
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
