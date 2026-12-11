# Seattle, WA experiment — 2026-12-09

A Tareek run for Seattle, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Seattle keeps the knobs of its example, **1.15**. The total is **1.006** with a sample of 10% (the example at 12% gave 0.972).

The run of the same region before the campaign was the example `seattle-20261202`
(12% sample, 16-CPU server). This run replaces it; the old folder is in the git history of this repository.

- **Experiment ID:** `sea_p10_k115_10iter`
- **Region:** 3 Washington counties — King (`53033`), Snohomish (`53061`), Pierce (`53053`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~1 h 38 min total (plans 14 min, MATSim 51 min, evaluation 18 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | `seattle-20261202` (before the campaign) | This run |
|---|---:|---:|
| Sample | 12% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 489,771 | 408,182 |
| Count total (sim/obs) | 0.972 | **1.006** |
| Per-station ratio CV | 0.346 | 0.341 |
| Correlation | 0.854 | 0.857 |
| Trips per person (NHTS ratio) | 0.907 | 0.906 |

The two runs differ only in the campaign settings: the sample (12% to 10%), the threads and heap, and the GTFS feed age. The level and the spread stay almost the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/seattle-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/seattle-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `seattle-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.06, rail 0.01 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | one combined Puget Sound feed (King County Metro, Sound Transit, Pierce Transit, the state ferries and others), Community Transit, Kitsap Transit and smaller feeds; copies of the same trips are kept once | Mobility Database |
| Shops, schools and other places | from the Washington OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

38,710 agents (9.5% of all agents) cross the region boundary: 18,848 visitors, 14,496
residents who go out and come back, and 5,366 through cars. The level comes from the
HPMS car volume at the boundary stations (397,588 car crossings per weekday, against
226,828 from NextGen: ×1.75).

### Trucks

54,969 truck trips: 2,883 inbound, 2,724 outbound, 601 through and 48,761 internal.
Trucks are 14.9% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/seattle-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/seattle-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_events.xml.gz?download=true) | 1.6 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_network.xml.gz?download=true) | 20.1 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_transitSchedule.xml.gz?download=true) | 7.3 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/counts.xml?download=true) | 79 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_plans.xml.gz?download=true) | 488.2 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_persons.csv.gz?download=true) | 8.0 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_trips.csv.gz?download=true) | 39.0 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_legs.csv.gz?download=true) | 38.1 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/output_transitVehicles.xml.gz?download=true) | 54 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/seattle-20261209/10.linkstats.txt.gz?download=true) | 39.1 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "seattle-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/seattle-20261209/config_used.json config/seattle.json
python run_experiment.py --config config/seattle.json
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
makes them again from the config. The first run downloads the Washington OSM extract,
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
- [`experiment_20261209_124503.log`](experiment_20261209_124503.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 4,017,729 |
| Agents simulated | 408,182 (109,210 work · 205,293 non-work · 38,710 outside · 54,969 trucks) |
| Stuck agents | 2,762 (0.7%) |
| Network | 251,445 nodes · 565,185 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 68.8% · ride 20.8% · school bus 6.0% · walk 1.4% · pt 3.0% |

---

## Headline results

Simulated against observed link volumes at **87 directional counts** (57 count sites,
2,088 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **1.006** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 1.016 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.341 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.857 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 22.9% | > 85% | CHECK |
| MAE / RMSE | 747 / 1,183 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.26 |
| Morning | 4–9 | 0.95 |
| Midday | 10–17 | 1.02 |
| Evening | 18–23 | 1.16 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Mean trip length (km) | 14.6 | 13.7 | 1.06 |
| Median trip length (km) | 8.7 | 6.9 | 1.25 |
| Car share (driver) | 67.7% | 64.1% | +3.6 pp |
| Ride share (passenger) | 20.9% | 23.3% | -2.4 pp |
| Transit share | 3.4% | 1.5% | +1.8 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 34 of the 87 counts are above 1.1, 24 are between 0.9 and 1.1, and 29 are below 0.9.
  The middle 80% of the counts are between 0.69 and 1.38.
- The lowest counts: `S207AA dir5` (0.19), `S207AA dir1` (0.22), `R001AA dir5` (0.46), `R091AA dir1` (0.55). The highest: `R49RAA dir1` (2.25), `D10AAA dir3` (2.20), `D10AAA dir7` (2.20).
- **The evening is high (1.16)**, as in the example of 2026-12-02 and in Portland and New York, and **the night is low (0.26)**, as in all regions.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/seattle-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D10AAA_3_linkid_561051.png"><img src="evaluation/device_reports/device_FHA_53_D10AAA_3_linkid_561051.png" width="100%"></a><br><sub>D10AAA dir3 (link 561051)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D10AAA_7_linkid_157296.png"><img src="evaluation/device_reports/device_FHA_53_D10AAA_7_linkid_157296.png" width="100%"></a><br><sub>D10AAA dir7 (link 157296)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D12AAA_3_linkid_155342.png"><img src="evaluation/device_reports/device_FHA_53_D12AAA_3_linkid_155342.png" width="100%"></a><br><sub>D12AAA dir3 (link 155342)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D12AAA_7_linkid_145016.png"><img src="evaluation/device_reports/device_FHA_53_D12AAA_7_linkid_145016.png" width="100%"></a><br><sub>D12AAA dir7 (link 145016)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D13AAA_3_linkid_115022.png"><img src="evaluation/device_reports/device_FHA_53_D13AAA_3_linkid_115022.png" width="100%"></a><br><sub>D13AAA dir3 (link 115022)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D13AAA_7_linkid_400214.png"><img src="evaluation/device_reports/device_FHA_53_D13AAA_7_linkid_400214.png" width="100%"></a><br><sub>D13AAA dir7 (link 400214)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D14AAA_1_linkid_100836.png"><img src="evaluation/device_reports/device_FHA_53_D14AAA_1_linkid_100836.png" width="100%"></a><br><sub>D14AAA dir1 (link 100836)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D14AAA_5_linkid_574680.png"><img src="evaluation/device_reports/device_FHA_53_D14AAA_5_linkid_574680.png" width="100%"></a><br><sub>D14AAA dir5 (link 574680)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D1NAAA_1_linkid_59572.png"><img src="evaluation/device_reports/device_FHA_53_D1NAAA_1_linkid_59572.png" width="100%"></a><br><sub>D1NAAA dir1 (link 59572)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D3AAAA_3_linkid_257307.png"><img src="evaluation/device_reports/device_FHA_53_D3AAAA_3_linkid_257307.png" width="100%"></a><br><sub>D3AAAA dir3 (link 257307)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_D3AAAA_7_linkid_424268.png"><img src="evaluation/device_reports/device_FHA_53_D3AAAA_7_linkid_424268.png" width="100%"></a><br><sub>D3AAAA dir7 (link 424268)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P19AAA_3_linkid_405431.png"><img src="evaluation/device_reports/device_FHA_53_P19AAA_3_linkid_405431.png" width="100%"></a><br><sub>P19AAA dir3 (link 405431)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P19AAA_7_linkid_105704.png"><img src="evaluation/device_reports/device_FHA_53_P19AAA_7_linkid_105704.png" width="100%"></a><br><sub>P19AAA dir7 (link 105704)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P1NAAA_1_linkid_8162.png"><img src="evaluation/device_reports/device_FHA_53_P1NAAA_1_linkid_8162.png" width="100%"></a><br><sub>P1NAAA dir1 (link 8162)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P1SAAA_5_linkid_180932.png"><img src="evaluation/device_reports/device_FHA_53_P1SAAA_5_linkid_180932.png" width="100%"></a><br><sub>P1SAAA dir5 (link 180932)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P20AAA_3_linkid_351635.png"><img src="evaluation/device_reports/device_FHA_53_P20AAA_3_linkid_351635.png" width="100%"></a><br><sub>P20AAA dir3 (link 351635)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P20AAA_7_linkid_179276.png"><img src="evaluation/device_reports/device_FHA_53_P20AAA_7_linkid_179276.png" width="100%"></a><br><sub>P20AAA dir7 (link 179276)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P3NAAA_1_linkid_276180.png"><img src="evaluation/device_reports/device_FHA_53_P3NAAA_1_linkid_276180.png" width="100%"></a><br><sub>P3NAAA dir1 (link 276180)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P3SAAA_5_linkid_472027.png"><img src="evaluation/device_reports/device_FHA_53_P3SAAA_5_linkid_472027.png" width="100%"></a><br><sub>P3SAAA dir5 (link 472027)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P6AAAA_1_linkid_66470.png"><img src="evaluation/device_reports/device_FHA_53_P6AAAA_1_linkid_66470.png" width="100%"></a><br><sub>P6AAAA dir1 (link 66470)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_P6AAAA_5_linkid_65100.png"><img src="evaluation/device_reports/device_FHA_53_P6AAAA_5_linkid_65100.png" width="100%"></a><br><sub>P6AAAA dir5 (link 65100)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R001AA_1_linkid_3616.png"><img src="evaluation/device_reports/device_FHA_53_R001AA_1_linkid_3616.png" width="100%"></a><br><sub>R001AA dir1 (link 3616)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R001AA_5_linkid_196995.png"><img src="evaluation/device_reports/device_FHA_53_R001AA_5_linkid_196995.png" width="100%"></a><br><sub>R001AA dir5 (link 196995)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R017AA_3_linkid_306531.png"><img src="evaluation/device_reports/device_FHA_53_R017AA_3_linkid_306531.png" width="100%"></a><br><sub>R017AA dir3 (link 306531)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R017AA_7_linkid_228349.png"><img src="evaluation/device_reports/device_FHA_53_R017AA_7_linkid_228349.png" width="100%"></a><br><sub>R017AA dir7 (link 228349)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R034NA_1_linkid_1602.png"><img src="evaluation/device_reports/device_FHA_53_R034NA_1_linkid_1602.png" width="100%"></a><br><sub>R034NA dir1 (link 1602)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R034SA_5_linkid_485012.png"><img src="evaluation/device_reports/device_FHA_53_R034SA_5_linkid_485012.png" width="100%"></a><br><sub>R034SA dir5 (link 485012)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R038AA_3_linkid_207341.png"><img src="evaluation/device_reports/device_FHA_53_R038AA_3_linkid_207341.png" width="100%"></a><br><sub>R038AA dir3 (link 207341)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R038AA_7_linkid_207342.png"><img src="evaluation/device_reports/device_FHA_53_R038AA_7_linkid_207342.png" width="100%"></a><br><sub>R038AA dir7 (link 207342)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R039AA_3_linkid_440581.png"><img src="evaluation/device_reports/device_FHA_53_R039AA_3_linkid_440581.png" width="100%"></a><br><sub>R039AA dir3 (link 440581)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R039AA_7_linkid_370658.png"><img src="evaluation/device_reports/device_FHA_53_R039AA_7_linkid_370658.png" width="100%"></a><br><sub>R039AA dir7 (link 370658)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R044EA_3_linkid_217927.png"><img src="evaluation/device_reports/device_FHA_53_R044EA_3_linkid_217927.png" width="100%"></a><br><sub>R044EA dir3 (link 217927)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R044WA_7_linkid_280108.png"><img src="evaluation/device_reports/device_FHA_53_R044WA_7_linkid_280108.png" width="100%"></a><br><sub>R044WA dir7 (link 280108)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R046AA_5_linkid_571277.png"><img src="evaluation/device_reports/device_FHA_53_R046AA_5_linkid_571277.png" width="100%"></a><br><sub>R046AA dir5 (link 571277)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R052EA_3_linkid_330666.png"><img src="evaluation/device_reports/device_FHA_53_R052EA_3_linkid_330666.png" width="100%"></a><br><sub>R052EA dir3 (link 330666)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R052WA_7_linkid_574858.png"><img src="evaluation/device_reports/device_FHA_53_R052WA_7_linkid_574858.png" width="100%"></a><br><sub>R052WA dir7 (link 574858)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R082NA_1_linkid_172083.png"><img src="evaluation/device_reports/device_FHA_53_R082NA_1_linkid_172083.png" width="100%"></a><br><sub>R082NA dir1 (link 172083)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R082SA_5_linkid_311174.png"><img src="evaluation/device_reports/device_FHA_53_R082SA_5_linkid_311174.png" width="100%"></a><br><sub>R082SA dir5 (link 311174)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R083AA_1_linkid_404711.png"><img src="evaluation/device_reports/device_FHA_53_R083AA_1_linkid_404711.png" width="100%"></a><br><sub>R083AA dir1 (link 404711)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R083AA_5_linkid_404712.png"><img src="evaluation/device_reports/device_FHA_53_R083AA_5_linkid_404712.png" width="100%"></a><br><sub>R083AA dir5 (link 404712)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R090NA_1_linkid_126934.png"><img src="evaluation/device_reports/device_FHA_53_R090NA_1_linkid_126934.png" width="100%"></a><br><sub>R090NA dir1 (link 126934)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R090SA_5_linkid_126758.png"><img src="evaluation/device_reports/device_FHA_53_R090SA_5_linkid_126758.png" width="100%"></a><br><sub>R090SA dir5 (link 126758)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R091AA_1_linkid_239886.png"><img src="evaluation/device_reports/device_FHA_53_R091AA_1_linkid_239886.png" width="100%"></a><br><sub>R091AA dir1 (link 239886)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R091AA_5_linkid_419303.png"><img src="evaluation/device_reports/device_FHA_53_R091AA_5_linkid_419303.png" width="100%"></a><br><sub>R091AA dir5 (link 419303)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R092AA_1_linkid_290988.png"><img src="evaluation/device_reports/device_FHA_53_R092AA_1_linkid_290988.png" width="100%"></a><br><sub>R092AA dir1 (link 290988)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R092AA_5_linkid_308339.png"><img src="evaluation/device_reports/device_FHA_53_R092AA_5_linkid_308339.png" width="100%"></a><br><sub>R092AA dir5 (link 308339)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R101AA_1_linkid_334363.png"><img src="evaluation/device_reports/device_FHA_53_R101AA_1_linkid_334363.png" width="100%"></a><br><sub>R101AA dir1 (link 334363)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R106AA_3_linkid_256634.png"><img src="evaluation/device_reports/device_FHA_53_R106AA_3_linkid_256634.png" width="100%"></a><br><sub>R106AA dir3 (link 256634)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R106AA_7_linkid_118189.png"><img src="evaluation/device_reports/device_FHA_53_R106AA_7_linkid_118189.png" width="100%"></a><br><sub>R106AA dir7 (link 118189)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R107EA_3_linkid_349508.png"><img src="evaluation/device_reports/device_FHA_53_R107EA_3_linkid_349508.png" width="100%"></a><br><sub>R107EA dir3 (link 349508)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R107WA_7_linkid_101040.png"><img src="evaluation/device_reports/device_FHA_53_R107WA_7_linkid_101040.png" width="100%"></a><br><sub>R107WA dir7 (link 101040)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R112AA_1_linkid_258546.png"><img src="evaluation/device_reports/device_FHA_53_R112AA_1_linkid_258546.png" width="100%"></a><br><sub>R112AA dir1 (link 258546)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R112AA_5_linkid_384876.png"><img src="evaluation/device_reports/device_FHA_53_R112AA_5_linkid_384876.png" width="100%"></a><br><sub>R112AA dir5 (link 384876)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R113AA_1_linkid_36626.png"><img src="evaluation/device_reports/device_FHA_53_R113AA_1_linkid_36626.png" width="100%"></a><br><sub>R113AA dir1 (link 36626)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R113AA_5_linkid_303270.png"><img src="evaluation/device_reports/device_FHA_53_R113AA_5_linkid_303270.png" width="100%"></a><br><sub>R113AA dir5 (link 303270)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R117AA_3_linkid_527347.png"><img src="evaluation/device_reports/device_FHA_53_R117AA_3_linkid_527347.png" width="100%"></a><br><sub>R117AA dir3 (link 527347)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R117AA_7_linkid_48706.png"><img src="evaluation/device_reports/device_FHA_53_R117AA_7_linkid_48706.png" width="100%"></a><br><sub>R117AA dir7 (link 48706)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_R49RAA_1_linkid_396164.png"><img src="evaluation/device_reports/device_FHA_53_R49RAA_1_linkid_396164.png" width="100%"></a><br><sub>R49RAA dir1 (link 396164)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S189AA_1_linkid_108608.png"><img src="evaluation/device_reports/device_FHA_53_S189AA_1_linkid_108608.png" width="100%"></a><br><sub>S189AA dir1 (link 108608)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S189AA_5_linkid_108606.png"><img src="evaluation/device_reports/device_FHA_53_S189AA_5_linkid_108606.png" width="100%"></a><br><sub>S189AA dir5 (link 108606)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S202AA_1_linkid_533097.png"><img src="evaluation/device_reports/device_FHA_53_S202AA_1_linkid_533097.png" width="100%"></a><br><sub>S202AA dir1 (link 533097)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S204AA_1_linkid_177033.png"><img src="evaluation/device_reports/device_FHA_53_S204AA_1_linkid_177033.png" width="100%"></a><br><sub>S204AA dir1 (link 177033)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S204AA_5_linkid_530653.png"><img src="evaluation/device_reports/device_FHA_53_S204AA_5_linkid_530653.png" width="100%"></a><br><sub>S204AA dir5 (link 530653)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S207AA_1_linkid_581680.png"><img src="evaluation/device_reports/device_FHA_53_S207AA_1_linkid_581680.png" width="100%"></a><br><sub>S207AA dir1 (link 581680)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S207AA_5_linkid_581497.png"><img src="evaluation/device_reports/device_FHA_53_S207AA_5_linkid_581497.png" width="100%"></a><br><sub>S207AA dir5 (link 581497)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S208AA_1_linkid_477690.png"><img src="evaluation/device_reports/device_FHA_53_S208AA_1_linkid_477690.png" width="100%"></a><br><sub>S208AA dir1 (link 477690)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S208AA_5_linkid_575799.png"><img src="evaluation/device_reports/device_FHA_53_S208AA_5_linkid_575799.png" width="100%"></a><br><sub>S208AA dir5 (link 575799)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S209AA_1_linkid_463632.png"><img src="evaluation/device_reports/device_FHA_53_S209AA_1_linkid_463632.png" width="100%"></a><br><sub>S209AA dir1 (link 463632)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S209AA_5_linkid_244785.png"><img src="evaluation/device_reports/device_FHA_53_S209AA_5_linkid_244785.png" width="100%"></a><br><sub>S209AA dir5 (link 244785)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S533AA_3_linkid_294346.png"><img src="evaluation/device_reports/device_FHA_53_S533AA_3_linkid_294346.png" width="100%"></a><br><sub>S533AA dir3 (link 294346)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S533AA_7_linkid_294347.png"><img src="evaluation/device_reports/device_FHA_53_S533AA_7_linkid_294347.png" width="100%"></a><br><sub>S533AA dir7 (link 294347)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S547AA_3_linkid_260471.png"><img src="evaluation/device_reports/device_FHA_53_S547AA_3_linkid_260471.png" width="100%"></a><br><sub>S547AA dir3 (link 260471)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S547AA_7_linkid_456559.png"><img src="evaluation/device_reports/device_FHA_53_S547AA_7_linkid_456559.png" width="100%"></a><br><sub>S547AA dir7 (link 456559)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S809NA_1_linkid_194188.png"><img src="evaluation/device_reports/device_FHA_53_S809NA_1_linkid_194188.png" width="100%"></a><br><sub>S809NA dir1 (link 194188)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S809SA_5_linkid_194155.png"><img src="evaluation/device_reports/device_FHA_53_S809SA_5_linkid_194155.png" width="100%"></a><br><sub>S809SA dir5 (link 194155)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S824AA_1_linkid_513638.png"><img src="evaluation/device_reports/device_FHA_53_S824AA_1_linkid_513638.png" width="100%"></a><br><sub>S824AA dir1 (link 513638)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S824AA_5_linkid_305802.png"><img src="evaluation/device_reports/device_FHA_53_S824AA_5_linkid_305802.png" width="100%"></a><br><sub>S824AA dir5 (link 305802)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S825EA_3_linkid_417758.png"><img src="evaluation/device_reports/device_FHA_53_S825EA_3_linkid_417758.png" width="100%"></a><br><sub>S825EA dir3 (link 417758)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S825WA_7_linkid_306525.png"><img src="evaluation/device_reports/device_FHA_53_S825WA_7_linkid_306525.png" width="100%"></a><br><sub>S825WA dir7 (link 306525)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S826AA_3_linkid_400018.png"><img src="evaluation/device_reports/device_FHA_53_S826AA_3_linkid_400018.png" width="100%"></a><br><sub>S826AA dir3 (link 400018)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S826AA_7_linkid_154018.png"><img src="evaluation/device_reports/device_FHA_53_S826AA_7_linkid_154018.png" width="100%"></a><br><sub>S826AA dir7 (link 154018)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S837NA_1_linkid_583658.png"><img src="evaluation/device_reports/device_FHA_53_S837NA_1_linkid_583658.png" width="100%"></a><br><sub>S837NA dir1 (link 583658)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S837SA_5_linkid_295300.png"><img src="evaluation/device_reports/device_FHA_53_S837SA_5_linkid_295300.png" width="100%"></a><br><sub>S837SA dir5 (link 295300)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S839AA_1_linkid_396933.png"><img src="evaluation/device_reports/device_FHA_53_S839AA_1_linkid_396933.png" width="100%"></a><br><sub>S839AA dir1 (link 396933)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S839AA_5_linkid_396943.png"><img src="evaluation/device_reports/device_FHA_53_S839AA_5_linkid_396943.png" width="100%"></a><br><sub>S839AA dir5 (link 396943)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S901AA_3_linkid_204786.png"><img src="evaluation/device_reports/device_FHA_53_S901AA_3_linkid_204786.png" width="100%"></a><br><sub>S901AA dir3 (link 204786)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_53_S901AA_7_linkid_405316.png"><img src="evaluation/device_reports/device_FHA_53_S901AA_7_linkid_405316.png" width="100%"></a><br><sub>S901AA dir7 (link 405316)</sub></td>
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
