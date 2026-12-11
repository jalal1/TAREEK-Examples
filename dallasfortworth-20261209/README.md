# Dallas-Fort Worth, TX experiment — 2026-12-09

A Tareek run for Dallas-Fort Worth, compared against FHA directional traffic counts.
This is the first run of the **paper campaign**. It runs every region again with the
same machine, the same sample (10%) and the same fixed settings, so that the regions
can be compared with each other. Only the demand knobs, the counties and the transit
seeds change from region to region. For Dallas-Fort Worth the two demand knobs are
**1.90**. With the knobs at 1.15 and 1.50 the totals were 0.633 and 0.741 (8% runs,
see below). With 1.90 the total is **0.847**. The trips per traveller match the NHTS
survey (1.04, residents only); the knobs give plans for 118% of the residents, against 73.4% who travel on a day in the survey (the plans also include the workers who live outside the region).

- **Experiment ID:** `dfw_p10_k190_10iter`
- **Region:** Dallas, Tarrant, Collin and Denton counties, Texas (`48113`, `48439`, `48085`, `48121`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.90, `nonwork_trip_share` 1.90
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~3 h 50 min total (network 12 min, plans 26 min, MATSim 2 h 45 min, evaluation 26 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

The four counties hold most of the people of the Dallas-Fort Worth metropolitan area.
Ellis, Johnson, Kaufman, Rockwall, Parker and the other outer counties are outside the
region; their traffic comes in as outside traffic.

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

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/dallasfortworth-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/dallasfortworth-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `dallasfortworth-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.007, rail 0.004 (blend 0.5 with the survey) | ACS 2023 5-year commute shares of the four counties: bus 0.7%, rail 0.4% |
| Transit feeds | DART (bus, light rail, streetcar), Trinity Metro (bus and TEXRail), DCTA, City of Cleburne | Mobility Database. Two small feeds (McKinney Avenue trolley, Dallas Host Committee shuttle) did not convert and are skipped. The DCTA and Cleburne feeds are marked "inactive", but these agencies have no other feed, so Tareek uses them. |
| Shops, schools and other places | from the Texas OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Why the demand knobs are 1.90

The knobs scale the work and non-work plans to correct for the trips that the survey
does not record. Dallas-Fort Worth needed more than the other regions (Los Angeles,
Chicago and Phoenix use 1.50, Houston 1.45). The first two runs were made before the
campaign, at an 8% sample on a 16-CPU server:

| | Knobs 1.15 (8%) | Knobs 1.50 (8%) | Knobs 1.90 (10%, this run) |
|---|---:|---:|---:|
| Agents | | 664,223 | 976,311 |
| Count total (sim/obs) | 0.633 | 0.741 | **0.847** |
| Per-station ratio CV | 0.264 | 0.239 | 0.217 |

From 1.15 to 1.90 the knobs went up by 65% and the count total went up by 34%. With the demand check corrected on 2026-12-10: residents only, trucks and outside traffic left out, the trips per traveller match the survey (1.04 of NHTS in this run), so the knobs do not add trips per traveller; they add travellers: plans for 118% of the residents, against 73.4% who travel on a day in the survey (the plans also include the workers who live outside the region).

### Outside traffic

83,040 agents (8.5% of all agents) cross the region boundary: 45,993 visitors, 35,043
residents who go out and come back, and 2,004 through cars. The level comes from the
HPMS car volume at the boundary stations (848,500 car crossings per weekday, against
403,652 from NextGen: ×2.10).

### Trucks

100,164 truck trips: 8,467 inbound, 8,121 outbound, 2,205 through and 81,371 internal.
Trucks are 11.2% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/dallasfortworth-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/dallasfortworth-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_events.xml.gz?download=true) | 3.9 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_network.xml.gz?download=true) | 31.1 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_transitSchedule.xml.gz?download=true) | 2.0 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/counts.xml?download=true) | 29 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_plans.xml.gz?download=true) | 1.2 GB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_persons.csv.gz?download=true) | 19.3 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_trips.csv.gz?download=true) | 96.0 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_legs.csv.gz?download=true) | 85.7 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/output_transitVehicles.xml.gz?download=true) | 20 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/dallasfortworth-20261209/10.linkstats.txt.gz?download=true) | 70.5 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "dallasfortworth-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/dallasfortworth-20261209/config_used.json config/dallasfortworth.json
python run_experiment.py --config config/dallasfortworth.json
```

Before you start, change these values in the config for your machine:

| Field | Value in this run | Change to |
|-------|-------------------|-----------|
| `data.data_dir` | server path | `"../data"`, or set the `TAREEK_DATA_DIR` environment variable |
| `matsim.java_executable` | server path to Java 25 | your Java 25 (or remove it and set `TAREEK_JAVA_25`) |
| `matsim.heap_size_gb` | 160 | less than your RAM (this run needs about 60 GB) |
| `plan_generation.num_processes` | 32 | your CPU count, or less |

MATSim 2026.0 needs Java 25 and its library folder:
`python scripts/install_matsim.py matsim_2026`.

Output goes to `experiments/<experiment-id>/`. The large files (`network.xml`,
`plans.xml`, the MATSim `output/` folder) are **not** in this folder. The run above
makes them again from the config. The first run downloads the Texas OSM extract,
the GTFS feeds and the HPMS road data of Texas.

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
- [`experiment_20261209_052536.log`](experiment_20261209_052536.log) — the run log

### Key parameters

| Parameter | Value | Notes |
|-----------|-------|-------|
| `scaling_factor` (population) | **0.10** | 10% sample of the full population (campaign setting) |
| MATSim iterations | **10** | |
| `matsim.version` | `matsim_2026` | MATSim 2026.0 |
| `controller.mobsim` | **hermes** | `hermes.endTime` 36:00:00 |
| `flowCapacityFactor` | 0.10 | equal to the scaling factor, copied to hermes |
| `storageCapacityFactor` | 0.12 | 1.2 × the flow factor, copied to hermes |
| `countsScaleFactor` | 10 | 1 / flowCapacityFactor |
| `work_scaling_multiplier` | **1.90** | under-reporting correction, tuned for Dallas-Fort Worth |
| `nonwork_trip_share` | **1.90** | under-reporting correction, tuned for Dallas-Fort Worth |
| `modes.bus.config_rate` / `modes.rail.config_rate` | 0.007 / 0.004 | ACS 2023 transit shares, blend 0.5 with the survey |
| `od_matrix.boundary_policy` | `drop` | the outside traffic stream replaces the boundary commuters |
| `external.total_source` | `stations` | level from the HPMS boundary car volume |
| `freight.model` | `trucks` | internal level `hpms` |

### Scenario scale

| | |
|---|---|
| Total population (4 counties) | 6,700,052 |
| Agents simulated | 976,311 (302,364 work · 490,743 non-work · 83,040 outside · 100,164 trucks) |
| Stuck agents | 5,072 (0.5%) |
| Network | 375,202 nodes · 837,384 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 72.9% · ride 20.3% · school bus 5.1% · walk 1.3% · pt 0.3% |

---

## Headline results

Simulated against observed link volumes at **32 directional counts** (16 count sites,
768 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.847** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.809 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.217 | < 0.35 | PASS |
| Correlation (sim vs obs) | 0.865 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 18.0% | > 85% | CHECK |
| MAE / RMSE | 788 / 1,126 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.23 |
| Morning | 4–9 | 0.77 |
| Midday | 10–17 | 0.93 |
| Evening | 18–23 | 0.87 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.93 | 2.82 | 1.04 |
| Mean trip length (km) | 14.8 | 13.7 | 1.08 |
| Median trip length (km) | 8.9 | 6.9 | 1.29 |
| Car share (driver) | 71.6% | 64.1% | +7.5 pp |
| Ride share (passenger) | 20.4% | 23.3% | -2.9 pp |
| Transit share | 1.2% | 1.5% | -0.4 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 3 of the 32 counts are above 1.1, 7 are between 0.9 and 1.1, and 22 are below 0.9.
  The middle 80% of the counts are between 0.61 and 0.97. The spread between the
  stations is small (CV 0.22); most of the error is the level.
- The lowest counts are at sites `S55` (0.53 and 0.75), `A130` (0.58 and 0.61) and
  `S148` (0.64 and 0.67). The highest are at `A191` (1.18 and 1.29) and one direction
  of `S126` (1.22).
- **The morning is lower (0.77) than the midday (0.93)**, and **the night is low
  (0.23)** as in the other regions: the plans have few trips between midnight and 4 h.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/dallasfortworth-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S17_1_linkid_53379.png"><img src="evaluation/device_reports/device_FHA_48_000S17_1_linkid_53379.png" width="100%"></a><br><sub>TX S17 dir1 (link 53379)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S17_5_linkid_271483.png"><img src="evaluation/device_reports/device_FHA_48_000S17_5_linkid_271483.png" width="100%"></a><br><sub>TX S17 dir5 (link 271483)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S26_1_linkid_544177.png"><img src="evaluation/device_reports/device_FHA_48_000S26_1_linkid_544177.png" width="100%"></a><br><sub>TX S26 dir1 (link 544177)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S26_5_linkid_510719.png"><img src="evaluation/device_reports/device_FHA_48_000S26_5_linkid_510719.png" width="100%"></a><br><sub>TX S26 dir5 (link 510719)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S55_3_linkid_9484.png"><img src="evaluation/device_reports/device_FHA_48_000S55_3_linkid_9484.png" width="100%"></a><br><sub>TX S55 dir3 (link 9484)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_000S55_7_linkid_9899.png"><img src="evaluation/device_reports/device_FHA_48_000S55_7_linkid_9899.png" width="100%"></a><br><sub>TX S55 dir7 (link 9899)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A109_1_linkid_80825.png"><img src="evaluation/device_reports/device_FHA_48_00A109_1_linkid_80825.png" width="100%"></a><br><sub>TX A109 dir1 (link 80825)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A109_5_linkid_80824.png"><img src="evaluation/device_reports/device_FHA_48_00A109_5_linkid_80824.png" width="100%"></a><br><sub>TX A109 dir5 (link 80824)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A130_3_linkid_325184.png"><img src="evaluation/device_reports/device_FHA_48_00A130_3_linkid_325184.png" width="100%"></a><br><sub>TX A130 dir3 (link 325184)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A130_7_linkid_300567.png"><img src="evaluation/device_reports/device_FHA_48_00A130_7_linkid_300567.png" width="100%"></a><br><sub>TX A130 dir7 (link 300567)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A191_3_linkid_693745.png"><img src="evaluation/device_reports/device_FHA_48_00A191_3_linkid_693745.png" width="100%"></a><br><sub>TX A191 dir3 (link 693745)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A191_7_linkid_489.png"><img src="evaluation/device_reports/device_FHA_48_00A191_7_linkid_489.png" width="100%"></a><br><sub>TX A191 dir7 (link 489)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A193_1_linkid_328377.png"><img src="evaluation/device_reports/device_FHA_48_00A193_1_linkid_328377.png" width="100%"></a><br><sub>TX A193 dir1 (link 328377)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A193_5_linkid_548631.png"><img src="evaluation/device_reports/device_FHA_48_00A193_5_linkid_548631.png" width="100%"></a><br><sub>TX A193 dir5 (link 548631)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A221_3_linkid_304060.png"><img src="evaluation/device_reports/device_FHA_48_00A221_3_linkid_304060.png" width="100%"></a><br><sub>TX A221 dir3 (link 304060)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A221_7_linkid_220088.png"><img src="evaluation/device_reports/device_FHA_48_00A221_7_linkid_220088.png" width="100%"></a><br><sub>TX A221 dir7 (link 220088)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A301_3_linkid_840945.png"><img src="evaluation/device_reports/device_FHA_48_00A301_3_linkid_840945.png" width="100%"></a><br><sub>TX A301 dir3 (link 840945)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00A301_7_linkid_840944.png"><img src="evaluation/device_reports/device_FHA_48_00A301_7_linkid_840944.png" width="100%"></a><br><sub>TX A301 dir7 (link 840944)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S126_1_linkid_735640.png"><img src="evaluation/device_reports/device_FHA_48_00S126_1_linkid_735640.png" width="100%"></a><br><sub>TX S126 dir1 (link 735640)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S126_5_linkid_527297.png"><img src="evaluation/device_reports/device_FHA_48_00S126_5_linkid_527297.png" width="100%"></a><br><sub>TX S126 dir5 (link 527297)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S148_1_linkid_355504.png"><img src="evaluation/device_reports/device_FHA_48_00S148_1_linkid_355504.png" width="100%"></a><br><sub>TX S148 dir1 (link 355504)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S148_5_linkid_580140.png"><img src="evaluation/device_reports/device_FHA_48_00S148_5_linkid_580140.png" width="100%"></a><br><sub>TX S148 dir5 (link 580140)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S220_1_linkid_828111.png"><img src="evaluation/device_reports/device_FHA_48_00S220_1_linkid_828111.png" width="100%"></a><br><sub>TX S220 dir1 (link 828111)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S220_5_linkid_434641.png"><img src="evaluation/device_reports/device_FHA_48_00S220_5_linkid_434641.png" width="100%"></a><br><sub>TX S220 dir5 (link 434641)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S237_3_linkid_112403.png"><img src="evaluation/device_reports/device_FHA_48_00S237_3_linkid_112403.png" width="100%"></a><br><sub>TX S237 dir3 (link 112403)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S237_7_linkid_101412.png"><img src="evaluation/device_reports/device_FHA_48_00S237_7_linkid_101412.png" width="100%"></a><br><sub>TX S237 dir7 (link 101412)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S361_1_linkid_735345.png"><img src="evaluation/device_reports/device_FHA_48_00S361_1_linkid_735345.png" width="100%"></a><br><sub>TX S361 dir1 (link 735345)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S361_5_linkid_293236.png"><img src="evaluation/device_reports/device_FHA_48_00S361_5_linkid_293236.png" width="100%"></a><br><sub>TX S361 dir5 (link 293236)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S394_3_linkid_556335.png"><img src="evaluation/device_reports/device_FHA_48_00S394_3_linkid_556335.png" width="100%"></a><br><sub>TX S394 dir3 (link 556335)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S394_7_linkid_493816.png"><img src="evaluation/device_reports/device_FHA_48_00S394_7_linkid_493816.png" width="100%"></a><br><sub>TX S394 dir7 (link 493816)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S524_3_linkid_595631.png"><img src="evaluation/device_reports/device_FHA_48_00S524_3_linkid_595631.png" width="100%"></a><br><sub>TX S524 dir3 (link 595631)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_48_00S524_7_linkid_150855.png"><img src="evaluation/device_reports/device_FHA_48_00S524_7_linkid_150855.png" width="100%"></a><br><sub>TX S524 dir7 (link 150855)</sub></td>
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
