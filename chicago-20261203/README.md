# Chicago, IL experiment — 2026-12-03

A Tareek run for three Illinois counties around Chicago, compared against FHA
directional traffic counts. It uses MATSim 2026.0, the HPMS road data of 2025 and the
parameter set of the other examples, with one change for Chicago: the two demand knobs
are **1.50** (most other examples use 1.15). A first run with the knobs at 1.15 gave a
total of 0.754. With 1.50 the total is 0.871, and the trips per traveller match the NHTS
survey (1.03, residents only); the knobs give plans for 96.2% of the residents, against 72.2% who travel on a day in the survey.

- **Experiment ID:** `chi_k150_06_10iter`
- **Region:** 3 Illinois counties — Cook (`17031`), DuPage (`17043`), Lake (`17097`)
- **Scaling factor:** `0.06` (6% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.50, `nonwork_trip_share` 1.50
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~2 h 45 min total (plans 27 min, MATSim 1 h 55 min, evaluation 20 min) on a 16-CPU / 58 GB server (14 threads, 40 GB heap)

The sample is 6% because the server has 58 GB of memory. With the knobs at 1.50, a 7%
sample would give about 635,000 agents; 6% gives 528,907, the same size as the first
run at 7%. The flow and storage factors follow the sample, so the counts are compared
at full scale (`countsScaleFactor` 16.67).

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/chicago-20261203/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/chicago-20261203/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `chicago-20261203/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Why the demand knobs are 1.50

The knobs scale the work and non-work plans to correct for the trips that the survey
does not record. With 1.15 the count total was 0.754, all time blocks were low, and 26
of the 34 counts were below 0.9. All runs below use the same 34 count directions.

| | Knobs 1.15 (7%) | Knobs 1.50 (6%) |
|---|---:|---:|
| Count total (sim/obs) | 0.754 | **0.871** |
| Interquartile mean | 0.691 | **0.820** |
| Per-station ratio CV | 0.375 | 0.394 |
| Correlation | 0.905 | **0.915** |
| GEH < 5 | 27.3% | **33.3%** |
| MAE | 311 veh/h | **284 veh/h** |
| Night / morning / midday / evening | 0.20 / 0.71 / 0.78 / 0.83 | 0.24 / 0.82 / 0.89 / 0.98 |

The knobs went up by 30% and the count total went up by 16%. The late evening (21-23 h) is now 1.08; it was 0.86. With the demand check corrected on 2026-12-10: residents only, trucks and outside traffic left out, the trips per traveller match the survey (1.03 of NHTS in this run), so the knobs do not add trips per traveller; they add travellers: plans for 96.2% of the residents, against 72.2% who travel on a day in the survey (the plans also include the workers who live outside the region).

### Outside traffic

88,631 agents (16.8% of all agents) cross the boundary of the three counties: 50,798
visitors, 37,208 residents who go out and come back, and 625 through cars. The level
comes from the HPMS car volume at the boundary stations (1,472,002 car crossings per
weekday, against 957,724 from NextGen: ×1.54).

### Trucks

40,650 truck trips: 7,346 inbound, 6,484 outbound, 1,740 through and 25,080 internal.
The internal level makes the planned truck-km equal to the HPMS truck-km of the three
counties: 6.05 million single-unit and 7.13 million combination truck-km per day (2025
data; 173 million vehicle-km per day on the HPMS roads).

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/chicago-20261203`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/chicago-20261203). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_events.xml.gz?download=true) | 2.1 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_network.xml.gz?download=true) | 22.7 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_transitSchedule.xml.gz?download=true) | 12.2 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/counts.xml?download=true) | 31 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_plans.xml.gz?download=true) | 775.7 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_persons.csv.gz?download=true) | 10.2 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_trips.csv.gz?download=true) | 52.8 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_legs.csv.gz?download=true) | 58.7 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/output_transitVehicles.xml.gz?download=true) | 57 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/chicago-20261203/10.linkstats.txt.gz?download=true) | 52.8 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "chicago-20261203/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/chicago-20261203/config_used.json config/chicago.json
python run_experiment.py --config config/chicago.json
```

Before you start, change these values in the config for your machine:

| Field | Value in this run | Change to |
|-------|-------------------|-----------|
| `data.data_dir` | server path | `"../data"`, or set the `TAREEK_DATA_DIR` environment variable |
| `matsim.java_executable` | server path to Java 25 | your Java 25 (or remove it and set `TAREEK_JAVA_25`) |
| `matsim.heap_size_gb` | 40 | less than your RAM |
| `plan_generation.num_processes` | 14 | your CPU count, or less |
| `network.rebuild_network` | false | true for the first run (no network on disk yet) |

MATSim 2026.0 needs Java 25 and its library folder:
`python scripts/install_matsim.py matsim_2026`.

Output goes to `experiments/<experiment-id>/`. The large files (`network.xml`,
`plans.xml`, the MATSim `output/` folder) are **not** in this folder. The run above
makes them again from the config. The first run downloads the Illinois OSM extract, the
GTFS feeds (CTA, Metra, Pace) and the HPMS road data of Illinois.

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
- [`experiment_20261203_010459.log`](experiment_20261203_010459.log) — the run log

### Key parameters

| Parameter | Value | Notes |
|-----------|-------|-------|
| `scaling_factor` (population) | **0.06** | 6% sample of the full population |
| MATSim iterations | **10** | innovation stops after iteration 8 |
| `matsim.version` | `matsim_2026` | MATSim 2026.0 |
| `controller.mobsim` | **hermes** | `hermes.endTime` 36:00:00 |
| `flowCapacityFactor` | 0.06 | equal to the scaling factor, copied to hermes |
| `storageCapacityFactor` | 0.072 | 1.2 × the flow factor, copied to hermes |
| `countsScaleFactor` | 16.67 | 1 / flowCapacityFactor |
| `work_scaling_multiplier` | **1.50** | under-reporting correction, tuned for Chicago |
| `nonwork_trip_share` | **1.50** | under-reporting correction, tuned for Chicago |
| `modes.bus.config_rate` / `modes.rail.config_rate` | 0.12 / 0.13 | Chicago transit seeds, blend 0.5 with the survey |
| `od_matrix.boundary_policy` | `drop` | the outside traffic stream replaces the boundary commuters |
| `external.total_source` | `stations` | level from the HPMS boundary car volume |
| `freight.model` | `trucks` | internal level `hpms` |
| `network.signal_speed_factor` | 0.7 | city arterials only |
| `counts.fha.month` | 10 | October 2024 counts |

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 6,921,456 |
| Agents simulated | 528,907 (135,379 work · 264,247 non-work · 88,631 outside · 40,650 trucks) |
| Stuck agents | 4,093 |
| Network | 269,272 nodes · 643,032 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 70.4% · ride 16.8% · pt 6.1% · school bus 4.4% · walk 2.3% |

---

## Headline results

Simulated against observed link volumes at **34 directional counts** (816
station-hours). Values are MATSim's count comparison, the average of iterations 1-10.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.871** | 1.0 ± 0.10 | LOW |
| Volume level (interquartile mean) | 0.820 | 1.0 ± 0.10 | LOW |
| Per-station ratio CV | 0.394 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.915 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 33.3% | > 85% | CHECK |
| MAE / RMSE | 284 / 511 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.24 |
| Morning | 4–9 | 0.82 |
| Midday | 10–17 | 0.89 |
| Evening | 18–23 | 0.98 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.91 | 2.82 | 1.03 |
| Median trip length (after the 1.25 network correction) | | | 0.88 |
| Mean trip length (after the 1.25 network correction) | | | 0.77 |
| Distance travelled per person | | | 0.80 |
| Car share (driver) | 64.9% | 64.1% | +0.8 pp |
| Ride share (passenger) | 19.9% | 23.3% | −3.3 pp |
| Transit share | 7.2% | 1.5% | +5.7 pp |

The survey reference is the national NHTS. Chicago has more transit than the national
mean (ACS 2023: 12.9% of commuters use transit in the three counties).

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 7 of the 34 counts are above 1.1, 6 are between 0.9 and 1.1, and 21 are below 0.9.
  The middle 80% of the counts are between 0.43 and 1.33.
- The lowest counts are station `001530` (0.22-0.29) and station `001190` (0.41-0.43).
- The trips are short: the mean trip length is 0.77 of the survey after the network
  correction, so the distance per person is 0.80 of the survey (residents only).
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/chicago-20261203/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001050_1_linkid_430023.png"><img src="evaluation/device_reports/device_FHA_17_001050_1_linkid_430023.png" width="100%"></a><br><sub>IL 001050 dir1 (link 430023)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001050_5_linkid_430021.png"><img src="evaluation/device_reports/device_FHA_17_001050_5_linkid_430021.png" width="100%"></a><br><sub>IL 001050 dir5 (link 430021)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001121-p2_1_linkid_562936.png"><img src="evaluation/device_reports/device_FHA_17_001121-p2_1_linkid_562936.png" width="100%"></a><br><sub>IL 001121-p2 dir1 (link 562936)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001121_1_linkid_88952.png"><img src="evaluation/device_reports/device_FHA_17_001121_1_linkid_88952.png" width="100%"></a><br><sub>IL 001121 dir1 (link 88952)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001125-p2_5_linkid_374298.png"><img src="evaluation/device_reports/device_FHA_17_001125-p2_5_linkid_374298.png" width="100%"></a><br><sub>IL 001125-p2 dir5 (link 374298)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001125_5_linkid_562926.png"><img src="evaluation/device_reports/device_FHA_17_001125_5_linkid_562926.png" width="100%"></a><br><sub>IL 001125 dir5 (link 562926)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001170_1_linkid_647413.png"><img src="evaluation/device_reports/device_FHA_17_001170_1_linkid_647413.png" width="100%"></a><br><sub>IL 001170 dir1 (link 647413)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001170_5_linkid_647412.png"><img src="evaluation/device_reports/device_FHA_17_001170_5_linkid_647412.png" width="100%"></a><br><sub>IL 001170 dir5 (link 647412)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001180_3_linkid_539722.png"><img src="evaluation/device_reports/device_FHA_17_001180_3_linkid_539722.png" width="100%"></a><br><sub>IL 001180 dir3 (link 539722)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001180_7_linkid_539721.png"><img src="evaluation/device_reports/device_FHA_17_001180_7_linkid_539721.png" width="100%"></a><br><sub>IL 001180 dir7 (link 539721)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001190_1_linkid_140698.png"><img src="evaluation/device_reports/device_FHA_17_001190_1_linkid_140698.png" width="100%"></a><br><sub>IL 001190 dir1 (link 140698)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001190_5_linkid_140699.png"><img src="evaluation/device_reports/device_FHA_17_001190_5_linkid_140699.png" width="100%"></a><br><sub>IL 001190 dir5 (link 140699)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001200_1_linkid_286373.png"><img src="evaluation/device_reports/device_FHA_17_001200_1_linkid_286373.png" width="100%"></a><br><sub>IL 001200 dir1 (link 286373)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001200_5_linkid_286372.png"><img src="evaluation/device_reports/device_FHA_17_001200_5_linkid_286372.png" width="100%"></a><br><sub>IL 001200 dir5 (link 286372)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001210_3_linkid_340598.png"><img src="evaluation/device_reports/device_FHA_17_001210_3_linkid_340598.png" width="100%"></a><br><sub>IL 001210 dir3 (link 340598)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001210_7_linkid_340597.png"><img src="evaluation/device_reports/device_FHA_17_001210_7_linkid_340597.png" width="100%"></a><br><sub>IL 001210 dir7 (link 340597)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001270_3_linkid_21555.png"><img src="evaluation/device_reports/device_FHA_17_001270_3_linkid_21555.png" width="100%"></a><br><sub>IL 001270 dir3 (link 21555)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001270_7_linkid_21556.png"><img src="evaluation/device_reports/device_FHA_17_001270_7_linkid_21556.png" width="100%"></a><br><sub>IL 001270 dir7 (link 21556)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001280_1_linkid_23943.png"><img src="evaluation/device_reports/device_FHA_17_001280_1_linkid_23943.png" width="100%"></a><br><sub>IL 001280 dir1 (link 23943)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001280_5_linkid_23944.png"><img src="evaluation/device_reports/device_FHA_17_001280_5_linkid_23944.png" width="100%"></a><br><sub>IL 001280 dir5 (link 23944)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001310_1_linkid_374509.png"><img src="evaluation/device_reports/device_FHA_17_001310_1_linkid_374509.png" width="100%"></a><br><sub>IL 001310 dir1 (link 374509)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001310_5_linkid_321196.png"><img src="evaluation/device_reports/device_FHA_17_001310_5_linkid_321196.png" width="100%"></a><br><sub>IL 001310 dir5 (link 321196)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001320_3_linkid_487320.png"><img src="evaluation/device_reports/device_FHA_17_001320_3_linkid_487320.png" width="100%"></a><br><sub>IL 001320 dir3 (link 487320)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001320_7_linkid_496973.png"><img src="evaluation/device_reports/device_FHA_17_001320_7_linkid_496973.png" width="100%"></a><br><sub>IL 001320 dir7 (link 496973)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001340_1_linkid_343082.png"><img src="evaluation/device_reports/device_FHA_17_001340_1_linkid_343082.png" width="100%"></a><br><sub>IL 001340 dir1 (link 343082)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001340_5_linkid_333300.png"><img src="evaluation/device_reports/device_FHA_17_001340_5_linkid_333300.png" width="100%"></a><br><sub>IL 001340 dir5 (link 333300)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001350_1_linkid_445117.png"><img src="evaluation/device_reports/device_FHA_17_001350_1_linkid_445117.png" width="100%"></a><br><sub>IL 001350 dir1 (link 445117)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001350_5_linkid_445118.png"><img src="evaluation/device_reports/device_FHA_17_001350_5_linkid_445118.png" width="100%"></a><br><sub>IL 001350 dir5 (link 445118)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001500_1_linkid_193379.png"><img src="evaluation/device_reports/device_FHA_17_001500_1_linkid_193379.png" width="100%"></a><br><sub>IL 001500 dir1 (link 193379)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001500_5_linkid_193378.png"><img src="evaluation/device_reports/device_FHA_17_001500_5_linkid_193378.png" width="100%"></a><br><sub>IL 001500 dir5 (link 193378)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001520_3_linkid_20088.png"><img src="evaluation/device_reports/device_FHA_17_001520_3_linkid_20088.png" width="100%"></a><br><sub>IL 001520 dir3 (link 20088)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001520_7_linkid_20115.png"><img src="evaluation/device_reports/device_FHA_17_001520_7_linkid_20115.png" width="100%"></a><br><sub>IL 001520 dir7 (link 20115)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001530_3_linkid_282627.png"><img src="evaluation/device_reports/device_FHA_17_001530_3_linkid_282627.png" width="100%"></a><br><sub>IL 001530 dir3 (link 282627)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_17_001530_7_linkid_282628.png"><img src="evaluation/device_reports/device_FHA_17_001530_7_linkid_282628.png" width="100%"></a><br><sub>IL 001530 dir7 (link 282628)</sub></td>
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
