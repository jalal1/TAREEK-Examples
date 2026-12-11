# Washington, DC-MD-VA experiment — 2026-12-09

A Tareek run for Washington, DC, compared against FHA directional traffic counts.
It is a run of the **paper campaign**: every region runs again on the same machine,
with the same sample (10%) and the same fixed settings, so that the regions can be
compared with each other. Only the demand knobs, the counties and the transit seeds
change from region to region. Washington keeps the knobs of its example, **1.15**. The total is **0.914** (the example of 2026-12-02 gave 0.916). **The per-station ratio CV is 0.759, above the campaign bar of 0.6**: see the note on the Georgia Avenue corridor below.

The example [washingtondc-20261202](../washingtondc-20261202/) is the run of the same region before the
campaign (10% sample, 16-CPU server). It stays in this repository.

- **Experiment ID:** `dc_p10_k115_10iter`
- **Region:** the District of Columbia (`11001`), 2 Maryland counties — Montgomery (`24031`), Prince George's (`24033`) — and 3 Virginia counties and cities — Fairfax (`51059`), Arlington (`51013`), Alexandria (`51510`)
- **Scaling factor:** `0.10` (10% population sample) · **MATSim iterations:** 10 · **Mobsim:** `hermes` (MATSim 2026.0, Java 25)
- **Demand:** person-first, NHTS 2022 · **Knobs:** `work_scaling_multiplier` 1.15, `nonwork_trip_share` 1.15
- **Outside traffic:** on (visitors, residents who go out, through cars)
- **Trucks:** truck model on (boundary, through and internal trucks), HPMS road data of 2025
- **Runtime:** ~1 h 52 min total (plans 16 min, MATSim 56 min, evaluation 16 min) on a 64-CPU / 245 GB server (32 threads, 160 GB heap)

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

| | [washingtondc-20261202](../washingtondc-20261202/) | This run |
|---|---:|---:|
| Sample | 10% | 10% |
| Knobs | 1.15 | 1.15 |
| Agents | 492,207 | 492,207 |
| Count total (sim/obs) | 0.916 | **0.914** |
| Per-station ratio CV | 0.756 | 0.759 |
| Correlation | 0.849 | 0.846 |
| Trips per person (NHTS ratio) | 1.029 | 1.029 |

The two runs differ only in the campaign settings: the threads and heap and the GTFS feed age (both runs use a 10% sample and MATSim 2026). The level and the spread stay the same.

---

## Full report

**[`report.html`](https://jalal1.github.io/TAREEK-Examples/washingtondc-20261209/report.html)** is the complete experiment report: the verdict, the
demand check against the household survey, the count validation, the trucks, and all the
evaluation figures. It loads its images from the `evaluation/` folder next to it.

> **How to open it:** [view the report online](https://jalal1.github.io/TAREEK-Examples/washingtondc-20261209/report.html). To view it offline, clone
> [TAREEK-Examples](https://github.com/jalal1/TAREEK-Examples) (or download it as a ZIP file) and open
> `washingtondc-20261209/report.html` in a web browser. Keep the `evaluation/` folder next to
> `report.html`, because the report loads its images from it.

To make the same report for your own run:

```bash
python scripts/experiment_report.py experiments/<experiment-id> --no-pdf --link-images
```

---

## Region data

| Item | Value | Source |
|------|-------|--------|
| Transit seeds | bus 0.05, rail 0.09 (blend 0.5 with the survey) | ACS 2023 commute shares |
| Transit feeds | WMATA (Metrobus and Metrorail), VRE, the Maryland MTA feeds, Ride On, TheBus, Fairfax Connector, Arlington Transit, DASH and others | Mobility Database |
| Shops, schools and other places | from the DC, Maryland and Virginia OSM extract (Geofabrik) | read with osmium, inside the Census county polygons |

### Outside traffic

140,668 agents (28.6% of all agents) cross the region boundary: 75,482 visitors, 58,767
residents who go out and come back, and 6,419 through cars. The level comes from the
HPMS car volume at the boundary stations (1,415,284 car crossings per weekday, against
876,377 from NextGen: ×1.61).

### Trucks

34,884 truck trips: 6,006 inbound, 5,213 outbound, 1,469 through and 22,196 internal.
Trucks are 9.9% of the agents.

---

## MATSim output (for TAREEK-Vis)

The MATSim output of this run is on Hugging Face, in
[`tareek-examples-matsim/washingtondc-20261209`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/tree/main/washingtondc-20261209). To play the simulation, download the
files into one folder and open that folder in [TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis).
TAREEK-Vis reads the `.gz` files directly; do not unzip them.

TAREEK-Vis needs only the events, the network and the transit schedule. The plans and the
transit vehicles, with the network and the config, let you run MATSim again; the CSV files
and the link volumes are the run's results as tables.

| File | Size | Contents |
|------|------|----------|
| [`output_events.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_events.xml.gz?download=true) | 1.8 GB | MATSim events of the last iteration |
| [`output_network.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_network.xml.gz?download=true) | 19.2 MB | Road and transit network |
| [`output_transitSchedule.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_transitSchedule.xml.gz?download=true) | 5.4 MB | Transit schedule |
| [`output_config.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_config.xml?download=true) | 55 KB | Full MATSim configuration |
| [`counts.xml`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/counts.xml?download=true) | 38 KB | Traffic counts used for the count validation |
| [`output_plans.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_plans.xml.gz?download=true) | 589.5 MB | Population and daily plans (selected plans of the last iteration) |
| [`output_persons.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_persons.csv.gz?download=true) | 8.9 MB | One row per agent (score, first activity and its location, subpopulation) |
| [`output_trips.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_trips.csv.gz?download=true) | 44.9 MB | One row per trip of the last iteration |
| [`output_legs.csv.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_legs.csv.gz?download=true) | 44.5 MB | One row per leg of the last iteration |
| [`output_transitVehicles.xml.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/output_transitVehicles.xml.gz?download=true) | 42 KB | Transit vehicles |
| [`10.linkstats.txt.gz`](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim/resolve/main/washingtondc-20261209/10.linkstats.txt.gz?download=true) | 36.3 MB | Hourly volume of every link, last iteration (at the sample size, not scaled up) |

To download all the files of this run in one step:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --include "washingtondc-20261209/*" --local-dir tareek-examples-matsim
```

---

## How to reproduce

This run used [`config_used.json`](config_used.json). To run it again, copy the config
into the `config/` folder and start it:

```bash
# from the repository root, with the virtualenv activated
cp examples/washingtondc-20261209/config_used.json config/washingtondc.json
python run_experiment.py --config config/washingtondc.json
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
makes them again from the config. The first run downloads the DC, Maryland and Virginia OSM extract,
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
- [`experiment_20261209_194112.log`](experiment_20261209_194112.log) — the run log

### Scenario scale

| | |
|---|---|
| Total population (6 counties) | 4,267,728 |
| Agents simulated | 492,207 (95,910 work · 220,745 non-work · 140,668 outside · 34,884 trucks) |
| Stuck agents | 4,714 (1.0%) |
| Network | 227,173 nodes · 496,183 links (roads and transit) |
| Simulated mode split (trips, last iteration) | car 66.8% · ride 21.5% · school bus 6.4% · walk 1.4% · pt 4.0% |

---

## Headline results

Simulated against observed link volumes at **42 directional counts** (28 count sites,
1,008 station-hours), from the run's count evaluation.

| Metric | Value | Target | Status |
|--------|------:|--------|:------:|
| **Overall volume (sim/obs)** | **0.914** | 1.0 ± 0.10 | PASS |
| Volume level (interquartile mean) | 0.911 | 1.0 ± 0.10 | PASS |
| Per-station ratio CV | 0.759 | < 0.35 | CHECK |
| Correlation (sim vs obs) | 0.846 | > 0.85 | CHECK |
| % hourly counts with GEH < 5 | 24.2% | > 85% | CHECK |
| MAE / RMSE | 677 / 1,040 veh/h | | |

### Time of day

| Block | Hours | Sim/obs |
|-------|-------|----:|
| Night | 0–3 | 0.20 |
| Morning | 4–9 | 0.85 |
| Midday | 10–17 | 0.99 |
| Evening | 18–23 | 0.91 |

### Demand against the survey (NHTS 2022)

Simulated side: the residents of the region only; trucks and outside traffic are left out, as in the survey (demand check corrected on 2026-12-10).

| Quantity | Simulated | NHTS 2022 | Ratio |
|----------|----------:|----------:|------:|
| Trips per person per day | 2.90 | 2.82 | 1.03 |
| Mean trip length (km) | 13.6 | 13.7 | 0.99 |
| Median trip length (km) | 8.4 | 6.9 | 1.21 |
| Car share (driver) | 65.7% | 64.1% | +1.6 pp |
| Ride share (passenger) | 21.6% | 23.3% | -1.7 pp |
| Transit share | 4.1% | 1.5% | +2.6 pp |

### Where the error is

| | |
|---|---|
| ![Station ratios](evaluation/station_ratio_dotplot.png) | ![Hourly error](evaluation/hourly_relative_error_box.png) |
| Sim/obs ratio per station, sorted | Signed relative error per hour, all stations |

- 10 of the 42 counts are above 1.1, 12 are between 0.9 and 1.1, and 20 are below 0.9.
  The middle 80% of the counts are between 0.62 and 1.55.
- The lowest counts: `90138 dir1` (0.41), `190086 dir3` (0.55), `P0089 dir5` (0.56), `190096 dir3` (0.61). The highest: `S30012 dir5` (4.84), `S30013 dir1` (4.33), `S30029 dir3` (2.78).
- **Why the CV is high (0.759).** Three of the 42 stations carry most of the spread: Georgia Avenue NW where it crosses the DC–Maryland line (`FHA_11_S30012_5` 4.84, `FHA_11_S30013_1` 4.33, about 10,500 vehicles a day per direction observed and 45,000 to 52,000 simulated) and Pennsylvania Avenue SE (`FHA_11_S30029_3` 2.78). The counters are matched correctly (2 to 5 m from the right link, the right direction). Both avenues are tagged `trunk` in OpenStreetMap, and the signal delay of Tareek slows only `primary`, `secondary` and `tertiary` roads, so these signalized avenues keep 48 to 80 km/h and a high capacity and draw through traffic at these points. The other trunk stations fit well (median ratio 1.06 over 13 stations), so this is a local corridor error of the model, not a count error. Without the three stations the CV would be 0.45; they are kept in all the numbers of this page. Extending the signal delay to urban trunk roads is left for later work, because it would change a fixed setting of the campaign.
- **The night is low (0.20)**, as in all regions.
- More figures are in [`evaluation/`](evaluation/). The full set, with captions, is in
  [`report.html`](https://jalal1.github.io/TAREEK-Examples/washingtondc-20261209/report.html).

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
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S10022_5_linkid_486265.png"><img src="evaluation/device_reports/device_FHA_11_S10022_5_linkid_486265.png" width="100%"></a><br><sub>S10022 dir5 (link 486265)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S10023_1_linkid_256261.png"><img src="evaluation/device_reports/device_FHA_11_S10023_1_linkid_256261.png" width="100%"></a><br><sub>S10023 dir1 (link 256261)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S30004_7_linkid_488018.png"><img src="evaluation/device_reports/device_FHA_11_S30004_7_linkid_488018.png" width="100%"></a><br><sub>S30004 dir7 (link 488018)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S30005_3_linkid_488033.png"><img src="evaluation/device_reports/device_FHA_11_S30005_3_linkid_488033.png" width="100%"></a><br><sub>S30005 dir3 (link 488033)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S30012_5_linkid_404544.png"><img src="evaluation/device_reports/device_FHA_11_S30012_5_linkid_404544.png" width="100%"></a><br><sub>S30012 dir5 (link 404544)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S30013_1_linkid_45606.png"><img src="evaluation/device_reports/device_FHA_11_S30013_1_linkid_45606.png" width="100%"></a><br><sub>S30013 dir1 (link 45606)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_11_S30029_3_linkid_429559.png"><img src="evaluation/device_reports/device_FHA_11_S30029_3_linkid_429559.png" width="100%"></a><br><sub>S30029 dir3 (link 429559)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0006_1_linkid_465849.png"><img src="evaluation/device_reports/device_FHA_24_0P0006_1_linkid_465849.png" width="100%"></a><br><sub>P0006 dir1 (link 465849)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0006_5_linkid_176927.png"><img src="evaluation/device_reports/device_FHA_24_0P0006_5_linkid_176927.png" width="100%"></a><br><sub>P0006 dir5 (link 176927)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0043_1_linkid_418405.png"><img src="evaluation/device_reports/device_FHA_24_0P0043_1_linkid_418405.png" width="100%"></a><br><sub>P0043 dir1 (link 418405)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0043_5_linkid_215757.png"><img src="evaluation/device_reports/device_FHA_24_0P0043_5_linkid_215757.png" width="100%"></a><br><sub>P0043 dir5 (link 215757)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0055_1_linkid_239805.png"><img src="evaluation/device_reports/device_FHA_24_0P0055_1_linkid_239805.png" width="100%"></a><br><sub>P0055 dir1 (link 239805)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0055_5_linkid_453424.png"><img src="evaluation/device_reports/device_FHA_24_0P0055_5_linkid_453424.png" width="100%"></a><br><sub>P0055 dir5 (link 453424)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0060_1_linkid_114606.png"><img src="evaluation/device_reports/device_FHA_24_0P0060_1_linkid_114606.png" width="100%"></a><br><sub>P0060 dir1 (link 114606)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0060_5_linkid_57067.png"><img src="evaluation/device_reports/device_FHA_24_0P0060_5_linkid_57067.png" width="100%"></a><br><sub>P0060 dir5 (link 57067)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0089_1_linkid_124853.png"><img src="evaluation/device_reports/device_FHA_24_0P0089_1_linkid_124853.png" width="100%"></a><br><sub>P0089 dir1 (link 124853)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_24_0P0089_5_linkid_124854.png"><img src="evaluation/device_reports/device_FHA_24_0P0089_5_linkid_124854.png" width="100%"></a><br><sub>P0089 dir5 (link 124854)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090078_1_linkid_146047.png"><img src="evaluation/device_reports/device_FHA_51_090078_1_linkid_146047.png" width="100%"></a><br><sub>90078 dir1 (link 146047)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090078_5_linkid_127566.png"><img src="evaluation/device_reports/device_FHA_51_090078_5_linkid_127566.png" width="100%"></a><br><sub>90078 dir5 (link 127566)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090106_3_linkid_378324.png"><img src="evaluation/device_reports/device_FHA_51_090106_3_linkid_378324.png" width="100%"></a><br><sub>90106 dir3 (link 378324)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090138_1_linkid_480467.png"><img src="evaluation/device_reports/device_FHA_51_090138_1_linkid_480467.png" width="100%"></a><br><sub>90138 dir1 (link 480467)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090170_1_linkid_158380.png"><img src="evaluation/device_reports/device_FHA_51_090170_1_linkid_158380.png" width="100%"></a><br><sub>90170 dir1 (link 158380)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090170_5_linkid_158379.png"><img src="evaluation/device_reports/device_FHA_51_090170_5_linkid_158379.png" width="100%"></a><br><sub>90170 dir5 (link 158379)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090176_1_linkid_110169.png"><img src="evaluation/device_reports/device_FHA_51_090176_1_linkid_110169.png" width="100%"></a><br><sub>90176 dir1 (link 110169)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090176_5_linkid_469038.png"><img src="evaluation/device_reports/device_FHA_51_090176_5_linkid_469038.png" width="100%"></a><br><sub>90176 dir5 (link 469038)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090240_3_linkid_47047.png"><img src="evaluation/device_reports/device_FHA_51_090240_3_linkid_47047.png" width="100%"></a><br><sub>90240 dir3 (link 47047)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090240_7_linkid_22366.png"><img src="evaluation/device_reports/device_FHA_51_090240_7_linkid_22366.png" width="100%"></a><br><sub>90240 dir7 (link 22366)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_090272_1_linkid_56780.png"><img src="evaluation/device_reports/device_FHA_51_090272_1_linkid_56780.png" width="100%"></a><br><sub>90272 dir1 (link 56780)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190029_7_linkid_363860.png"><img src="evaluation/device_reports/device_FHA_51_190029_7_linkid_363860.png" width="100%"></a><br><sub>190029 dir7 (link 363860)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190057_5_linkid_398336.png"><img src="evaluation/device_reports/device_FHA_51_190057_5_linkid_398336.png" width="100%"></a><br><sub>190057 dir5 (link 398336)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190072_5_linkid_255955.png"><img src="evaluation/device_reports/device_FHA_51_190072_5_linkid_255955.png" width="100%"></a><br><sub>190072 dir5 (link 255955)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190073_5_linkid_281171.png"><img src="evaluation/device_reports/device_FHA_51_190073_5_linkid_281171.png" width="100%"></a><br><sub>190073 dir5 (link 281171)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190086_3_linkid_377951.png"><img src="evaluation/device_reports/device_FHA_51_190086_3_linkid_377951.png" width="100%"></a><br><sub>190086 dir3 (link 377951)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190086_7_linkid_467028.png"><img src="evaluation/device_reports/device_FHA_51_190086_7_linkid_467028.png" width="100%"></a><br><sub>190086 dir7 (link 467028)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190092_1_linkid_57123.png"><img src="evaluation/device_reports/device_FHA_51_190092_1_linkid_57123.png" width="100%"></a><br><sub>190092 dir1 (link 57123)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190092_5_linkid_281964.png"><img src="evaluation/device_reports/device_FHA_51_190092_5_linkid_281964.png" width="100%"></a><br><sub>190092 dir5 (link 281964)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190096_3_linkid_475745.png"><img src="evaluation/device_reports/device_FHA_51_190096_3_linkid_475745.png" width="100%"></a><br><sub>190096 dir3 (link 475745)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190096_7_linkid_138238.png"><img src="evaluation/device_reports/device_FHA_51_190096_7_linkid_138238.png" width="100%"></a><br><sub>190096 dir7 (link 138238)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190097_3_linkid_364936.png"><img src="evaluation/device_reports/device_FHA_51_190097_3_linkid_364936.png" width="100%"></a><br><sub>190097 dir3 (link 364936)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_190097_7_linkid_432025.png"><img src="evaluation/device_reports/device_FHA_51_190097_7_linkid_432025.png" width="100%"></a><br><sub>190097 dir7 (link 432025)</sub></td>
</tr>
<tr>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_401624_1_linkid_476909.png"><img src="evaluation/device_reports/device_FHA_51_401624_1_linkid_476909.png" width="100%"></a><br><sub>401624 dir1 (link 476909)</sub></td>
<td width="25%"><a href="evaluation/device_reports/device_FHA_51_401624_5_linkid_60461.png"><img src="evaluation/device_reports/device_FHA_51_401624_5_linkid_60461.png" width="100%"></a><br><sub>401624 dir5 (link 60461)</sub></td>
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
