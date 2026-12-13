# TAREEK examples

> 🗺️ **Website: [jalal1.github.io/TAREEK-Examples](https://jalal1.github.io/TAREEK-Examples/)**.
> A map of all the examples. Click a pin to see the runs of a region, their results,
> and their full reports. You do not need to download anything.

This repository contains the results of complete [TAREEK](https://github.com/jalal1/TAREEK)
runs for real regions. Each folder has the configuration of one run, the full
experiment report, the evaluation figures and data, and a `README.md` that explains the
run and its results.

TAREEK is the program that makes the runs. This repository has no TAREEK code. To make
your own run, install TAREEK. Its web app and its smoke tests use only a small copy of each
example (`README.md`, `config_used.json` and `config.xml`), which stays in TAREEK's
[`examples/`](https://github.com/jalal1/TAREEK/tree/main/examples) folder.

The MATSim output of every example (events, plans, network, transit schedule and vehicles,
config, counts, the persons, trips and legs tables and the hourly link volumes)
is on Hugging Face: [Jalalk1/tareek-examples-matsim](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim),
one folder per example with the same name. Open a folder in
[TAREEK-Vis](https://github.com/jalal1/TAREEK-Vis) to play the simulation.

The [`benchmark/`](benchmark/) folder holds the scripts of TAREEK-Bench, the dataset and
benchmark built from the paper-campaign examples. They rebuild its tables, its quality report
and its two tasks from the example folders here and the files on Hugging Face.

## About the TAREEK-Bench dataset

This section is the datasheet of TAREEK-Bench. The README of each example folder gives
the details of one region: its counties, settings, files and results.

- **Purpose.** To give machine learning and transportation research one set of
  agent-based traffic simulations of many U.S. regions, built the same way and paired
  with real hourly traffic counts.
- **What it holds.** Version 1.0 holds 10 regions.
  [`benchmark/data/regions.csv`](benchmark/data/regions.csv) lists their folders; the
  other folders of this repository are older runs, or runs that did not pass the release
  rules of the paper. Each region has a synthetic population with daily plans, the road
  and transit network, the simulation of one average weekday, and the count stations
  matched to the network, with their observed and simulated hourly volumes.
- **How we made it.** The TAREEK pipeline built every region from public national data
  (Census, LODES, ACS, NHTS, OpenStreetMap, GTFS, HPMS and FHWA traffic counts), on one
  machine, with the same settings for all regions except the demand level. The README of
  each example gives its settings.
- **No real persons.** The agents are synthetic. We build them from public aggregate
  statistics and the public-use records of the NHTS, and we draw their homes at random
  within census blocks. The counts are public aggregate volumes.
- **Uses.** The two benchmark tasks in [`benchmark/`](benchmark/) (correcting simulated
  volumes with counts, and estimating volumes on every road from a few sensors), demand
  calibration, what-if studies, and reference populations for generators of synthetic
  mobility. These are research scenarios: do not use them as an official planning model.
- **Known limits.** One average weekday, with no weekends or seasons. A 10% sample, which
  adds random noise to hourly volumes. The count stations sit mostly on freeways and major
  arterials, so the checks say little about local streets. The inputs come from different
  years, from the 2020 Census to the 2025 maps.
- **Maintenance.** The MATSim files are on Hugging Face, which keeps every change as a
  version. We will add regions in later versions and list each change below. Report
  problems in the [issue tracker](https://github.com/jalal1/TAREEK-Examples/issues).
- **Changes.** Version 1.0 (December 2026): the 10 regions of the TAREEK-Bench paper.

## Examples

"sim/obs" is the total simulated count divided by the total observed count at the count
stations (1.0 is a perfect total).

| Region | Date | Main result |
|--------|------|-------------|
| [Miami, FL](miami-20261210/) | 2026-12-10 | 3 counties (Miami-Dade, Broward, Palm Beach), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.915, CV 0.404, 64 count stations. New region, no tuning needed. ([report](https://jalal1.github.io/TAREEK-Examples/miami-20261210/report.html)) |
| [Los Angeles, CA](losangeles-20261209/) | 2026-12-09 | 2 counties (Los Angeles, Orange), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Los Angeles). sim/obs 0.811, CV 0.352, 32 count stations. The 2.5% run of 2026-12-02 gave 0.825 / 0.334. ([report](https://jalal1.github.io/TAREEK-Examples/losangeles-20261209/report.html)) |
| [New York, NY-NJ](newyork-20261209/) | 2026-12-09 | 10 counties (New York and New Jersey), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.965, CV 0.568 (just below the bar; too few transit trips), 42 count stations. The 3% run of 2026-12-01 gave 1.016 / 0.558. ([report](https://jalal1.github.io/TAREEK-Examples/newyork-20261209/report.html)) |
| [Chicago, IL](chicago-20261209/) | 2026-12-09 | 3 counties (Cook, DuPage, Lake), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Chicago). sim/obs 0.841, CV 0.394, 34 count stations. The 6% run of 2026-12-03 gave 0.871 / 0.394. ([report](https://jalal1.github.io/TAREEK-Examples/chicago-20261209/report.html)) |
| [Houston, TX](houston-20261209/) | 2026-12-09 | 3 counties (Harris, Fort Bend, Montgomery), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.45. sim/obs 0.808, CV 0.293, 18 count stations. The 8% run of 2026-12-02 gave 0.811 / 0.292. ([report](https://jalal1.github.io/TAREEK-Examples/houston-20261209/report.html)) |
| [Washington, DC-MD-VA](washingtondc-20261209/) | 2026-12-09 | DC + 5 Maryland and Virginia counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.914, CV 0.759 (above the bar: Georgia Avenue and Pennsylvania Avenue SE draw too much traffic; without those 3 stations 0.45), 42 count stations. The run of 2026-12-02 gave 0.916 / 0.756. ([report](https://jalal1.github.io/TAREEK-Examples/washingtondc-20261209/report.html)) |
| [Phoenix, AZ](phoenix-20261209/) | 2026-12-09 | Maricopa County, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.50. sim/obs 0.874, CV 0.671 (above the bar: Grand Avenue draws too much traffic; without that station 0.43), 51 count stations. The 9% run of 2026-12-04 gave 0.859 / 0.707. ([report](https://jalal1.github.io/TAREEK-Examples/phoenix-20261209/report.html)) |
| [Twin Cities, MN-WI](twincities-20261209/) | 2026-12-09 | 15 counties (Minnesota and Wisconsin), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.878, CV 0.270, 136 count stations. The 15% run of 2026-11-30 gave 0.878 / 0.286. ([report](https://jalal1.github.io/TAREEK-Examples/twincities-20261209/report.html)) |
| [Atlanta, GA](atlanta-20261209/) | 2026-12-09 | 4 counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Atlanta). sim/obs 0.889, CV 0.282, 69 count stations. Knobs 1.15 gave 0.762; trips per traveller 1.04 of NHTS (residents only). The 12% run of 2026-12-02 gave 0.761 / 0.294. ([report](https://jalal1.github.io/TAREEK-Examples/atlanta-20261209/report.html)) |
| [Seattle, WA](seattle-20261209/) | 2026-12-09 | 3 counties (King, Snohomish, Pierce), 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 1.006, CV 0.341, 87 count stations; evening high. The 12% run of 2026-12-02 gave 0.972 / 0.346. ([report](https://jalal1.github.io/TAREEK-Examples/seattle-20261209/report.html)) |
| [Denver, CO](denver-20261209/) | 2026-12-09 | 5 counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.802, CV 0.276, 46 count stations; level low at all times of the day. The 15% run of 2026-12-01 gave 0.785 / 0.280. ([report](https://jalal1.github.io/TAREEK-Examples/denver-20261209/report.html)) |
| [Portland, OR](portland-20261209/) | 2026-12-09 | Multnomah, Washington and Clackamas counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 1.027, CV 0.510, 43 count stations. The 20% run of 2026-12-01 gave 0.951 / 0.502. ([report](https://jalal1.github.io/TAREEK-Examples/portland-20261209/report.html)) |
| [Birmingham, AL](birmingham-20261209/) | 2026-12-09 | Jefferson and Shelby counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 0.867, CV 0.568, 35 count stations. The 25% run of 2026-12-01 gave 0.861 / 0.571. ([report](https://jalal1.github.io/TAREEK-Examples/birmingham-20261209/report.html)) |
| [Madison, WI](madison-20261209/) | 2026-12-09 | Dane County, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; knobs 1.15. sim/obs 1.011, CV 0.293, 53 count stations. The 25% run of 2026-12-01 gave 1.003 / 0.305. ([report](https://jalal1.github.io/TAREEK-Examples/madison-20261209/report.html)) |
| [Dallas-Fort Worth, TX](dallasfortworth-20261209/) | 2026-12-09 | Dallas, Tarrant, Collin and Denton counties, 10% sample (paper campaign: same server and fixed settings for all regions), NHTS 2022, MATSim 2026; demand knobs 1.90 (tuned for Dallas-Fort Worth). sim/obs 0.847, CV 0.217, 32 count stations. Knobs 1.15 and 1.50 gave 0.633 and 0.741 (8% runs); trips per traveller 1.04 of NHTS (residents only). ([report](https://jalal1.github.io/TAREEK-Examples/dallasfortworth-20261209/report.html)) |
| [Phoenix, AZ](phoenix-20261204/) | 2026-12-04 | Maricopa County, 9% sample, NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Phoenix). sim/obs 0.859, CV 0.707, 51 count stations (count set of 2026-12-03). New boundary stations for I-10 West and I-8 West (the network had cut them): Tonopah 0.06 -> 0.70; trips per traveller 1.04 of NHTS (residents only); 2 north-west arterial counts 2-5x (route choice). ([report](https://jalal1.github.io/TAREEK-Examples/phoenix-20261204/report.html)) |
| [Houston, TX](houston-20261202/) | 2026-12-02 | Harris, Fort Bend and Montgomery counties, 8% sample, NHTS 2022, MATSim 2026; demand knobs 1.45 (tuned for Houston). sim/obs 0.811, CV 0.292, 18 count stations (count set of 2026-12-03; was 0.863 / 0.485). Knobs 1.15 gave 0.743; trips per traveller 1.03 of NHTS (residents only). ([report](https://jalal1.github.io/TAREEK-Examples/houston-20261202/report.html)) |
| [Washington, DC-MD-VA](washingtondc-20261202/) | 2026-12-02 | DC + 5 Maryland and Virginia counties, 10% sample, NHTS 2022, the shared parameter set, MATSim 2026. sim/obs 0.916, CV 0.756, 42 count stations (count set of 2026-12-03; was 1.213 / 0.951 with the reversible express-lane counts); knobs 1.15. First DC run. ([report](https://jalal1.github.io/TAREEK-Examples/washingtondc-20261202/report.html)) |
| [Los Angeles, CA](losangeles-20261202/) | 2026-12-02 | 2 counties (Los Angeles, Orange), 2.5% sample, NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Los Angeles). sim/obs 0.825, CV 0.334, 32 count stations (count set of 2026-12-03; was 0.861 / 0.350). Knobs 1.15 gave 0.755; trips per traveller 1.03 of NHTS (residents only); trucks 14% of the volume at the stations. ([report](https://jalal1.github.io/TAREEK-Examples/losangeles-20261202/report.html)) |
| [Atlanta, GA](atlanta-20261202/) | 2026-12-02 | 4 counties, 12% sample, NHTS 2022, the shared parameter set, MATSim 2026. sim/obs 0.761, CV 0.294, 69 count stations (count set of 2026-12-03, without ramp counts; was 0.881 / 1.574); knobs 1.15. First Atlanta run; level low everywhere. ([report](https://jalal1.github.io/TAREEK-Examples/atlanta-20261202/report.html)) |
| [New York, NY-NJ](newyork-20261201/) | 2026-12-01 | 10 counties, 3% sample, NHTS 2022, the shared parameter set, MATSim 2026. sim/obs 1.016, CV 0.558, 42 count stations (count set of 2026-12-03; was 1.045 / 0.539); knobs 1.15. Midday and evening high (queues that do not clear); too few transit trips. ([report](https://jalal1.github.io/TAREEK-Examples/newyork-20261201/report.html)) |
| [Chicago, IL](chicago-20261203/) | 2026-12-03 | 3 counties (Cook, DuPage, Lake), 6% sample, NHTS 2022, MATSim 2026; demand knobs 1.50 (tuned for Chicago). sim/obs 0.871, CV 0.394, 34 count stations. Knobs 1.15 gave 0.754; trips per traveller 1.03 of NHTS (residents only); trips short (mean length 0.77 of NHTS). ([report](https://jalal1.github.io/TAREEK-Examples/chicago-20261203/report.html)) |
| [Twin Cities, MN-WI](twincities-20261130/) | 2026-11-30 | 15 counties, 15% sample, NHTS 2022, with outside traffic, the truck model and signal delay. sim/obs 0.878, CV 0.286, 136 count stations (count set of 2026-12-03; was 0.882 / 0.303); knobs 1.15. ([report](https://jalal1.github.io/TAREEK-Examples/twincities-20261130/report.html)) |

All runs use 10 MATSim iterations, the Hermes mobsim, person-first demand and freight. The runs of 2026-11-30 also have the outside traffic stream, the truck model
(boundary, through and internal trucks) and signal delay.
The README of each example gives the settings and the full results.

## How to open a report

Click **report** in the table above. The reports are on GitHub Pages
(`https://jalal1.github.io/TAREEK-Examples/<example>/report.html`).

To open a report offline, clone this repository:

```bash
git clone --depth 1 https://github.com/jalal1/TAREEK-Examples.git
```

Or, on the GitHub page, click **Code → Download ZIP** and extract it. Then open
`<example>/report.html` in a web browser. The report loads its images from the `evaluation/`
folder next to it. If you copy a report to a different location, copy its `evaluation/` folder
with it. If you download only `report.html`, the report shows no images.

## Folder contents

Each example folder has these items:

| Item | Contents |
|------|----------|
| `README.md` | The run, its settings and its results |
| `report.html` | The full experiment report (verdict, demand check, count validation, freight, figures) |
| `config_used.json` | The TAREEK configuration of the run (API keys are replaced with placeholders) |
| `config.xml` | The MATSim configuration of the run |
| `evaluation/` | Evaluation figures and data, including the per-hour figures of the report |
| `graphs/` | MATSim count comparison pages |
| `matsim_output/` | Small MATSim output files (count comparison, statistics) |
| `counts.xml`, `matched_devices.csv` | The count stations and their match to the road network |
| `experiment_summary.json`, `demand_budget.json`, `freight_summary.json`, `od_matrix_diagnostics.json` | Summary numbers of the run |
| `experiment_*.log` | The log of the run |

## Add your example

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

The results in this repository are available under the
[Creative Commons Attribution 4.0 International license (CC BY 4.0)](LICENSE).
When you use them, give credit to "TAREEK examples, https://github.com/jalal1/TAREEK-Examples".

Some content comes from other sources and has its own license. For example, the road
networks come from OpenStreetMap (© OpenStreetMap contributors, ODbL). See
[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

The TAREEK program has a different license (GPL-3.0-or-later). See the
[TAREEK repository](https://github.com/jalal1/TAREEK).
