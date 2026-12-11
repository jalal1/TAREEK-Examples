# Portland, OR experiment — 2026-12-09

A Tareek run for Portland, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Portland keeps the knobs of its example, **1.15**. The total is **1.027** with a sample of 10% (the example at 20% gave 0.951).

The run of the same region before the campaign was the example `portland-20261201`
(20% sample, 16-CPU server). This run replaces it; the old folder is in the git history of this repository.

- **Experiment ID:** `pdx_p10_k115_10iter`
- **Region:** 3 Oregon counties — Multnomah (`41051`), Washington (`41067`), Clackamas (`41005`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~1 h 15 min total (plans 10 min, MATSim 24 min, evaluation 10 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | `portland-20261201` (before the campaign) | This run |
|---|---:|---:|
| Sample | 20% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 391,747 | 196,055 |
| Count total (sim/obs) | 0.951 | **1.027** |
| Per-station ratio CV | 0.502 | 0.510 |
| Correlation | 0.938 | 0.945 |
| Trips per person (NHTS ratio) | 0.89 | 0.892 |

The two runs differ only in the campaign settings: the sample (20% to 10%), the threads and heap, and the GTFS feed age. The total goes up by 8% and the spread stays the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/portland-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/portland-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `portland-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.04, rail 0.02 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | TriMet bus, MAX and WES, the Portland Streetcar, C-TRAN, SMART and smaller feeds (feeds that are copies of other feeds or have no stops in the region are skipped) | Mobility Database |
| Shops, schools and other places | from the Oregon OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

24,553 agents (12.5% of all agents) cross the region boundary: 13,140 visitors, 9,420
residents who go out and come back, and 1,993 through cars. The level comes from the
HPMS car volume at the boundary stations (255,149 car crossings per weekday, against
288,152 from NextGen: ×0.89).

### Trucks

28,989 truck trips: 2,635 inbound, 3,080 outbound, 661 through and 22,613 internal.
Trucks are 16.9% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/portland-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/portland-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_events.xml.gz?download=true) | 760.7 MB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_network.xml.gz?download=true) | 11.3 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_transitSchedule.xml.gz?download=true) | 4.1 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/counts.xml?download=true) | 39 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_plans.xml.gz?download=true) | 243.3 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_persons.csv.gz?download=true) | 3.7 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_trips.csv.gz?download=true) | 18.2 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_legs.csv.gz?download=true) | 17.8 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/output_transitVehicles.xml.gz?download=true) | 18 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/portland-20261209/10.linkstats.txt.gz?download=true) | 21.6 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "portland-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/portland-20261209/config_used.json config/portland.json
python run_experiment.py --config config/portland.json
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
makes them again from the config. The first run downloads the Oregon OSM extract,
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
- [`experiment_20261209_101655.log`](experiment_20261209_101655.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (3 counties) | 1,836,859 |
| Agents simulated | 196,055 (48,104 work · 94,409 non-work · 24,553 outside · 28,989 trucks) |
| Stuck agents | 739 (0.4%) |
| Network | 135,519 nodes · 314,773 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 68.9% · ride 21.2% · school bus 6.1% · walk 1.3% · pt 2.6% |

---

## Headline results

Simulated against observed link volumes at **43 directional counts** (22 count sites,
1,032 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **1.027** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 1.012 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.510 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.945 | > 0.85 | PASS |
| % hourly counts with GEH < 5 | 30.4% | > 85% | CHECK |
| MAE / RMSE | 400 / 631 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.34 |
| Morning | 4–9 | 1.02 |
| Midday | 10–17 | 1.02 |
| Evening | 18–23 | 1.16 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.92 | 2.82 | 1.04 |
| Mean trip length (km) | 14.0 | 13.7 | 1.02 |
| Median trip length (km) | 8.6 | 6.9 | 1.24 |
| Car share (driver) | 67.7% | 64.1% | +3.6 pp |
| Ride share (passenger) | 21.3% | 23.3% | -2.0 pp |
| Transit share | 3.3% | 1.5% | +1.8 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 22 of the 43 counts are above 1.1, 3 are between 0.9 and 1.1, and 18 are below 0.9.
  The middle 80% of the counts are between 0.50 and 1.37.
- The lowest counts: `34005 dir3` (0.02), `34009 dir7` (0.44), `34009 dir3` (0.48), `3014 dir3` (0.50). The highest: `3008 dir1` (2.81), `3008 dir5` (2.76), `3007 dir3` (1.78).
- **The evening is high (1.16)**, as in the example of 2026-12-01 and in Seattle and New York, and **the night is low (0.34)**, as in all regions.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/portland-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003006_3_linkid_178256.png"><img src="evaluation/device_reports/device_FHA_41_003006_3_linkid_178256.png" width="100%"></a><br><sub>3006 dir3 (link 178256)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003006_7_linkid_178255.png"><img src="evaluation/device_reports/device_FHA_41_003006_7_linkid_178255.png" width="100%"></a><br><sub>3006 dir7 (link 178255)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003007_3_linkid_159325.png"><img src="evaluation/device_reports/device_FHA_41_003007_3_linkid_159325.png" width="100%"></a><br><sub>3007 dir3 (link 159325)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003007_7_linkid_159324.png"><img src="evaluation/device_reports/device_FHA_41_003007_7_linkid_159324.png" width="100%"></a><br><sub>3007 dir7 (link 159324)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003008_1_linkid_63027.png"><img src="evaluation/device_reports/device_FHA_41_003008_1_linkid_63027.png" width="100%"></a><br><sub>3008 dir1 (link 63027)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003008_5_linkid_63028.png"><img src="evaluation/device_reports/device_FHA_41_003008_5_linkid_63028.png" width="100%"></a><br><sub>3008 dir5 (link 63028)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003009_1_linkid_256315.png"><img src="evaluation/device_reports/device_FHA_41_003009_1_linkid_256315.png" width="100%"></a><br><sub>3009 dir1 (link 256315)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003009_5_linkid_256316.png"><img src="evaluation/device_reports/device_FHA_41_003009_5_linkid_256316.png" width="100%"></a><br><sub>3009 dir5 (link 256316)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003011_1_linkid_135986.png"><img src="evaluation/device_reports/device_FHA_41_003011_1_linkid_135986.png" width="100%"></a><br><sub>3011 dir1 (link 135986)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003011_5_linkid_2598.png"><img src="evaluation/device_reports/device_FHA_41_003011_5_linkid_2598.png" width="100%"></a><br><sub>3011 dir5 (link 2598)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003013_1_linkid_83971.png"><img src="evaluation/device_reports/device_FHA_41_003013_1_linkid_83971.png" width="100%"></a><br><sub>3013 dir1 (link 83971)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003013_5_linkid_83972.png"><img src="evaluation/device_reports/device_FHA_41_003013_5_linkid_83972.png" width="100%"></a><br><sub>3013 dir5 (link 83972)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003014_3_linkid_11199.png"><img src="evaluation/device_reports/device_FHA_41_003014_3_linkid_11199.png" width="100%"></a><br><sub>3014 dir3 (link 11199)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003014_7_linkid_11200.png"><img src="evaluation/device_reports/device_FHA_41_003014_7_linkid_11200.png" width="100%"></a><br><sub>3014 dir7 (link 11200)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003017_3_linkid_4592.png"><img src="evaluation/device_reports/device_FHA_41_003017_3_linkid_4592.png" width="100%"></a><br><sub>3017 dir3 (link 4592)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003017_7_linkid_4591.png"><img src="evaluation/device_reports/device_FHA_41_003017_7_linkid_4591.png" width="100%"></a><br><sub>3017 dir7 (link 4591)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003020_1_linkid_192124.png"><img src="evaluation/device_reports/device_FHA_41_003020_1_linkid_192124.png" width="100%"></a><br><sub>3020 dir1 (link 192124)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_003020_5_linkid_192123.png"><img src="evaluation/device_reports/device_FHA_41_003020_5_linkid_192123.png" width="100%"></a><br><sub>3020 dir5 (link 192123)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026001_3_linkid_252570.png"><img src="evaluation/device_reports/device_FHA_41_026001_3_linkid_252570.png" width="100%"></a><br><sub>26001 dir3 (link 252570)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026001_7_linkid_219275.png"><img src="evaluation/device_reports/device_FHA_41_026001_7_linkid_219275.png" width="100%"></a><br><sub>26001 dir7 (link 219275)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026003_3_linkid_164793.png"><img src="evaluation/device_reports/device_FHA_41_026003_3_linkid_164793.png" width="100%"></a><br><sub>26003 dir3 (link 164793)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026003_7_linkid_30567.png"><img src="evaluation/device_reports/device_FHA_41_026003_7_linkid_30567.png" width="100%"></a><br><sub>26003 dir7 (link 30567)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026014_3_linkid_235685.png"><img src="evaluation/device_reports/device_FHA_41_026014_3_linkid_235685.png" width="100%"></a><br><sub>26014 dir3 (link 235685)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026014_7_linkid_116246.png"><img src="evaluation/device_reports/device_FHA_41_026014_7_linkid_116246.png" width="100%"></a><br><sub>26014 dir7 (link 116246)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026016_1_linkid_91249.png"><img src="evaluation/device_reports/device_FHA_41_026016_1_linkid_91249.png" width="100%"></a><br><sub>26016 dir1 (link 91249)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026016_5_linkid_91368.png"><img src="evaluation/device_reports/device_FHA_41_026016_5_linkid_91368.png" width="100%"></a><br><sub>26016 dir5 (link 91368)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026018_1_linkid_52607.png"><img src="evaluation/device_reports/device_FHA_41_026018_1_linkid_52607.png" width="100%"></a><br><sub>26018 dir1 (link 52607)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026018_5_linkid_233622.png"><img src="evaluation/device_reports/device_FHA_41_026018_5_linkid_233622.png" width="100%"></a><br><sub>26018 dir5 (link 233622)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026022_1_linkid_59972.png"><img src="evaluation/device_reports/device_FHA_41_026022_1_linkid_59972.png" width="100%"></a><br><sub>26022 dir1 (link 59972)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026022_5_linkid_182836.png"><img src="evaluation/device_reports/device_FHA_41_026022_5_linkid_182836.png" width="100%"></a><br><sub>26022 dir5 (link 182836)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026028_3_linkid_164344.png"><img src="evaluation/device_reports/device_FHA_41_026028_3_linkid_164344.png" width="100%"></a><br><sub>26028 dir3 (link 164344)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_026028_7_linkid_164325.png"><img src="evaluation/device_reports/device_FHA_41_026028_7_linkid_164325.png" width="100%"></a><br><sub>26028 dir7 (link 164325)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034004_3_linkid_216415.png"><img src="evaluation/device_reports/device_FHA_41_034004_3_linkid_216415.png" width="100%"></a><br><sub>34004 dir3 (link 216415)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034004_7_linkid_216414.png"><img src="evaluation/device_reports/device_FHA_41_034004_7_linkid_216414.png" width="100%"></a><br><sub>34004 dir7 (link 216414)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034005_3_linkid_1535.png"><img src="evaluation/device_reports/device_FHA_41_034005_3_linkid_1535.png" width="100%"></a><br><sub>34005 dir3 (link 1535)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034007_3_linkid_56289.png"><img src="evaluation/device_reports/device_FHA_41_034007_3_linkid_56289.png" width="100%"></a><br><sub>34007 dir3 (link 56289)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034007_7_linkid_199080.png"><img src="evaluation/device_reports/device_FHA_41_034007_7_linkid_199080.png" width="100%"></a><br><sub>34007 dir7 (link 199080)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034008_1_linkid_168891.png"><img src="evaluation/device_reports/device_FHA_41_034008_1_linkid_168891.png" width="100%"></a><br><sub>34008 dir1 (link 168891)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034008_5_linkid_92705.png"><img src="evaluation/device_reports/device_FHA_41_034008_5_linkid_92705.png" width="100%"></a><br><sub>34008 dir5 (link 92705)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034009_3_linkid_20911.png"><img src="evaluation/device_reports/device_FHA_41_034009_3_linkid_20911.png" width="100%"></a><br><sub>34009 dir3 (link 20911)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034009_7_linkid_20912.png"><img src="evaluation/device_reports/device_FHA_41_034009_7_linkid_20912.png" width="100%"></a><br><sub>34009 dir7 (link 20912)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034010_3_linkid_230180.png"><img src="evaluation/device_reports/device_FHA_41_034010_3_linkid_230180.png" width="100%"></a><br><sub>34010 dir3 (link 230180)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_41_034010_7_linkid_112909.png"><img src="evaluation/device_reports/device_FHA_41_034010_7_linkid_112909.png" width="100%"></a><br><sub>34010 dir7 (link 112909)</sub></td>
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
