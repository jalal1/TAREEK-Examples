# Phoenix, AZ experiment — 2026-12-09

A Tareek run for Phoenix, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Phoenix keeps the knobs of its example, **1.50**. The total is **0.874** with a sample of 10% (the example at 9% gave 0.859). **The per-station ratio CV is 0.671, above the campaign bar of 0.6**: see the note on Grand Avenue below.

The example [phoenix-20261204](../phoenix-20261204/) is the run of the same region before the
campaign (9% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `phx_p10_k150_10iter`
- **Region:** Maricopa County, Arizona (`04013`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.50, `nonwork_trip_share` 1.50
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~2 h 17 min total (plans 26 min, MATSim 1 h 20 min, evaluation 21 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [phoenix-20261204](../phoenix-20261204/) | This run |
|---|---:|---:|
| Sample | 9% | 10% |
| Knobs | 1.50 | 1.50 |
| Agents | 531,760 | 591,119 |
| Count total (sim/obs) | 0.859 | **0.874** |
| Per-station ratio CV | 0.707 | 0.671 |
| Correlation | 0.879 | 0.885 |
| Trips per person (NHTS ratio) | 1.035 | 1.036 |

The two runs differ only in the campaign settings: the sample (9% to 10%), the threads and heap and the GTFS feed age. The level is a little higher and the spread a little smaller.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/phoenix-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/phoenix-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `phoenix-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.01, rail 0.002 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | Valley Metro (bus and light rail), Maricopa Express Transit and smaller feeds | Mobility Database |
| Shops, schools and other places | from the Arizona OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

30,457 agents (5.2% of all agents) cross the region boundary: 17,059 visitors, 11,772
residents who go out and come back, and 1,626 through cars. The level comes from the
HPMS car volume at the boundary stations (307,298 car crossings per weekday, against
207,654 from NextGen: ×1.48).

### Trucks

126,727 truck trips: 6,672 inbound, 6,981 outbound, 812 through and 112,262 internal.
Trucks are 22.6% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/phoenix-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/phoenix-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_events.xml.gz?download=true) | 2.3 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_network.xml.gz?download=true) | 25.8 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_transitSchedule.xml.gz?download=true) | 3.9 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/counts.xml?download=true) | 46 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_plans.xml.gz?download=true) | 688.8 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_persons.csv.gz?download=true) | 11.5 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_trips.csv.gz?download=true) | 54.9 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_legs.csv.gz?download=true) | 49.3 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/output_transitVehicles.xml.gz?download=true) | 22 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/phoenix-20261209/10.linkstats.txt.gz?download=true) | 48.5 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "phoenix-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/phoenix-20261209/config_used.json config/phoenix.json
python run_experiment.py --config config/phoenix.json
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
makes them again from the config. The first run downloads the Arizona OSM extract,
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
- [`experiment_20261209_213728.log`](experiment_20261209_213728.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (1 county) | 4,421,591 |
| Agents simulated | 591,119 (155,562 work · 278,373 non-work · 30,457 outside · 126,727 trucks) |
| Stuck agents | 354 (0.1%) |
| Network | 315,054 nodes · 702,554 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 71.7% · ride 20.7% · school bus 5.6% · walk 1.3% · pt 0.7% |

---

## Headline results

Simulated against observed link volumes at **51 directional counts** (27 count sites,
1,224 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.874** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.859 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.671 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.885 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 23.3% | > 85% | CHECK |
| MAE / RMSE | 687 / 1,120 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.22 |
| Morning | 4–9 | 0.83 |
| Midday | 10–17 | 0.92 |
| Evening | 18–23 | 0.94 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.92 | 2.82 | 1.04 |
| Mean trip length (km) | 14.8 | 13.7 | 1.08 |
| Median trip length (km) | 8.6 | 6.9 | 1.24 |
| Car share (driver) | 71.2% | 64.1% | +7.1 pp |
| Ride share (passenger) | 20.7% | 23.3% | -2.6 pp |
| Transit share | 1.1% | 1.5% | -0.4 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 10 of the 51 counts are above 1.1, 9 are between 0.9 and 1.1, and 32 are below 0.9.
  The middle 80% of the counts are between 0.54 and 1.35.
- The lowest counts: `101602 dir1` (0.26), `101602 dir5` (0.28), `100783 dir7` (0.35), `100023 dir7` (0.36). The highest: `101869 dir3` (4.75), `101866 dir7` (2.15), `101866 dir3` (2.10).
- **Why the CV is high (0.671).** One station of 51 carries most of the spread: Grand Avenue (`FHA_04_101869_3`, 10,330 vehicles a day observed, 49,075 simulated, 4.75); the next station on Grand Avenue is also high (`FHA_04_101866`, 2.1 in both directions). The counters are matched correctly (5 m from the right link, the right direction). Grand Avenue is tagged `trunk` in OpenStreetMap and runs diagonally across the street grid; the signal delay of Tareek slows only `primary`, `secondary` and `tertiary` roads, so this signalized avenue keeps 72 km/h and 6,000 vehicles an hour and becomes a shortcut. The other trunk stations fit well (median ratio 0.97 over 17 stations), so this is a local corridor error of the model, not a count error. Without that one station the CV would be 0.43; it is kept in all the numbers of this page. Extending the signal delay to urban trunk roads is left for later work, because it would change a fixed setting of the campaign.
- **The night is low (0.22)**, as in all regions, and the morning (0.83) is below the midday (0.92) and evening (0.94).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/phoenix-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100018_3_linkid_349556.png"><img src="evaluation/device_reports/device_FHA_04_100018_3_linkid_349556.png" width="100%"></a><br><sub>100018 dir3 (link 349556)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100018_7_linkid_399739.png"><img src="evaluation/device_reports/device_FHA_04_100018_7_linkid_399739.png" width="100%"></a><br><sub>100018 dir7 (link 399739)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100023_7_linkid_344662.png"><img src="evaluation/device_reports/device_FHA_04_100023_7_linkid_344662.png" width="100%"></a><br><sub>100023 dir7 (link 344662)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100075_3_linkid_435440.png"><img src="evaluation/device_reports/device_FHA_04_100075_3_linkid_435440.png" width="100%"></a><br><sub>100075 dir3 (link 435440)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100075_7_linkid_435416.png"><img src="evaluation/device_reports/device_FHA_04_100075_7_linkid_435416.png" width="100%"></a><br><sub>100075 dir7 (link 435416)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100078_3_linkid_553504.png"><img src="evaluation/device_reports/device_FHA_04_100078_3_linkid_553504.png" width="100%"></a><br><sub>100078 dir3 (link 553504)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100078_7_linkid_553497.png"><img src="evaluation/device_reports/device_FHA_04_100078_7_linkid_553497.png" width="100%"></a><br><sub>100078 dir7 (link 553497)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100079_3_linkid_426822.png"><img src="evaluation/device_reports/device_FHA_04_100079_3_linkid_426822.png" width="100%"></a><br><sub>100079 dir3 (link 426822)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100079_7_linkid_364087.png"><img src="evaluation/device_reports/device_FHA_04_100079_7_linkid_364087.png" width="100%"></a><br><sub>100079 dir7 (link 364087)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100082_3_linkid_108637.png"><img src="evaluation/device_reports/device_FHA_04_100082_3_linkid_108637.png" width="100%"></a><br><sub>100082 dir3 (link 108637)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100082_7_linkid_79743.png"><img src="evaluation/device_reports/device_FHA_04_100082_7_linkid_79743.png" width="100%"></a><br><sub>100082 dir7 (link 79743)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100086_3_linkid_86842.png"><img src="evaluation/device_reports/device_FHA_04_100086_3_linkid_86842.png" width="100%"></a><br><sub>100086 dir3 (link 86842)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100086_7_linkid_388968.png"><img src="evaluation/device_reports/device_FHA_04_100086_7_linkid_388968.png" width="100%"></a><br><sub>100086 dir7 (link 388968)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100087_3_linkid_26059.png"><img src="evaluation/device_reports/device_FHA_04_100087_3_linkid_26059.png" width="100%"></a><br><sub>100087 dir3 (link 26059)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100087_7_linkid_69070.png"><img src="evaluation/device_reports/device_FHA_04_100087_7_linkid_69070.png" width="100%"></a><br><sub>100087 dir7 (link 69070)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100091_3_linkid_413968.png"><img src="evaluation/device_reports/device_FHA_04_100091_3_linkid_413968.png" width="100%"></a><br><sub>100091 dir3 (link 413968)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100091_7_linkid_338510.png"><img src="evaluation/device_reports/device_FHA_04_100091_7_linkid_338510.png" width="100%"></a><br><sub>100091 dir7 (link 338510)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100122_3_linkid_235229.png"><img src="evaluation/device_reports/device_FHA_04_100122_3_linkid_235229.png" width="100%"></a><br><sub>100122 dir3 (link 235229)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100122_7_linkid_696100.png"><img src="evaluation/device_reports/device_FHA_04_100122_7_linkid_696100.png" width="100%"></a><br><sub>100122 dir7 (link 696100)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100783_3_linkid_506405.png"><img src="evaluation/device_reports/device_FHA_04_100783_3_linkid_506405.png" width="100%"></a><br><sub>100783 dir3 (link 506405)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100783_7_linkid_506404.png"><img src="evaluation/device_reports/device_FHA_04_100783_7_linkid_506404.png" width="100%"></a><br><sub>100783 dir7 (link 506404)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100788_3_linkid_683029.png"><img src="evaluation/device_reports/device_FHA_04_100788_3_linkid_683029.png" width="100%"></a><br><sub>100788 dir3 (link 683029)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100788_7_linkid_683028.png"><img src="evaluation/device_reports/device_FHA_04_100788_7_linkid_683028.png" width="100%"></a><br><sub>100788 dir7 (link 683028)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100920_1_linkid_316346.png"><img src="evaluation/device_reports/device_FHA_04_100920_1_linkid_316346.png" width="100%"></a><br><sub>100920 dir1 (link 316346)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100920_5_linkid_316355.png"><img src="evaluation/device_reports/device_FHA_04_100920_5_linkid_316355.png" width="100%"></a><br><sub>100920 dir5 (link 316355)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100922_1_linkid_581550.png"><img src="evaluation/device_reports/device_FHA_04_100922_1_linkid_581550.png" width="100%"></a><br><sub>100922 dir1 (link 581550)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100922_5_linkid_672123.png"><img src="evaluation/device_reports/device_FHA_04_100922_5_linkid_672123.png" width="100%"></a><br><sub>100922 dir5 (link 672123)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100926_1_linkid_129260.png"><img src="evaluation/device_reports/device_FHA_04_100926_1_linkid_129260.png" width="100%"></a><br><sub>100926 dir1 (link 129260)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100926_5_linkid_130412.png"><img src="evaluation/device_reports/device_FHA_04_100926_5_linkid_130412.png" width="100%"></a><br><sub>100926 dir5 (link 130412)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100971_1_linkid_353185.png"><img src="evaluation/device_reports/device_FHA_04_100971_1_linkid_353185.png" width="100%"></a><br><sub>100971 dir1 (link 353185)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100971_5_linkid_353186.png"><img src="evaluation/device_reports/device_FHA_04_100971_5_linkid_353186.png" width="100%"></a><br><sub>100971 dir5 (link 353186)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100979_1_linkid_690635.png"><img src="evaluation/device_reports/device_FHA_04_100979_1_linkid_690635.png" width="100%"></a><br><sub>100979 dir1 (link 690635)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_100979_5_linkid_254590.png"><img src="evaluation/device_reports/device_FHA_04_100979_5_linkid_254590.png" width="100%"></a><br><sub>100979 dir5 (link 254590)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101206_1_linkid_569753.png"><img src="evaluation/device_reports/device_FHA_04_101206_1_linkid_569753.png" width="100%"></a><br><sub>101206 dir1 (link 569753)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101206_5_linkid_569730.png"><img src="evaluation/device_reports/device_FHA_04_101206_5_linkid_569730.png" width="100%"></a><br><sub>101206 dir5 (link 569730)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101213_1_linkid_94271.png"><img src="evaluation/device_reports/device_FHA_04_101213_1_linkid_94271.png" width="100%"></a><br><sub>101213 dir1 (link 94271)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101213_5_linkid_94268.png"><img src="evaluation/device_reports/device_FHA_04_101213_5_linkid_94268.png" width="100%"></a><br><sub>101213 dir5 (link 94268)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101407_5_linkid_69941.png"><img src="evaluation/device_reports/device_FHA_04_101407_5_linkid_69941.png" width="100%"></a><br><sub>101407 dir5 (link 69941)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101408_3_linkid_704590.png"><img src="evaluation/device_reports/device_FHA_04_101408_3_linkid_704590.png" width="100%"></a><br><sub>101408 dir3 (link 704590)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101408_7_linkid_50765.png"><img src="evaluation/device_reports/device_FHA_04_101408_7_linkid_50765.png" width="100%"></a><br><sub>101408 dir7 (link 50765)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101422_3_linkid_299590.png"><img src="evaluation/device_reports/device_FHA_04_101422_3_linkid_299590.png" width="100%"></a><br><sub>101422 dir3 (link 299590)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101422_7_linkid_299591.png"><img src="evaluation/device_reports/device_FHA_04_101422_7_linkid_299591.png" width="100%"></a><br><sub>101422 dir7 (link 299591)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101602_1_linkid_150147.png"><img src="evaluation/device_reports/device_FHA_04_101602_1_linkid_150147.png" width="100%"></a><br><sub>101602 dir1 (link 150147)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101602_5_linkid_686696.png"><img src="evaluation/device_reports/device_FHA_04_101602_5_linkid_686696.png" width="100%"></a><br><sub>101602 dir5 (link 686696)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101823_3_linkid_322097.png"><img src="evaluation/device_reports/device_FHA_04_101823_3_linkid_322097.png" width="100%"></a><br><sub>101823 dir3 (link 322097)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101823_7_linkid_322096.png"><img src="evaluation/device_reports/device_FHA_04_101823_7_linkid_322096.png" width="100%"></a><br><sub>101823 dir7 (link 322096)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101866_3_linkid_370942.png"><img src="evaluation/device_reports/device_FHA_04_101866_3_linkid_370942.png" width="100%"></a><br><sub>101866 dir3 (link 370942)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101866_7_linkid_344821.png"><img src="evaluation/device_reports/device_FHA_04_101866_7_linkid_344821.png" width="100%"></a><br><sub>101866 dir7 (link 344821)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_101869_3_linkid_558643.png"><img src="evaluation/device_reports/device_FHA_04_101869_3_linkid_558643.png" width="100%"></a><br><sub>101869 dir3 (link 558643)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_104009_1_linkid_404734.png"><img src="evaluation/device_reports/device_FHA_04_104009_1_linkid_404734.png" width="100%"></a><br><sub>104009 dir1 (link 404734)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_04_104009_5_linkid_567942.png"><img src="evaluation/device_reports/device_FHA_04_104009_5_linkid_567942.png" width="100%"></a><br><sub>104009 dir5 (link 567942)</sub></td>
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
