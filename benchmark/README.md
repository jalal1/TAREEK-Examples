# TAREEK-Bench: scripts

These scripts build the TAREEK-Bench dataset tables, the quality report and
the two benchmark tasks from the example folders of this repository. They
rebuild every number, table and figure of the TAREEK-Bench paper.

Each step reads only the files that the step before wrote. A new region or a
new run therefore changes no text by hand.

## Where the data are

Each region has two folders with the same name:

- **GitHub (this repository):** the small files, such as the count stations
  (`matched_devices.csv`), the observed and simulated volume of every
  station-hour (`evaluation/volume_comparison.csv`), the run summaries and the
  report. Step 1 reads them from the example folders next to `benchmark/`.
- **Hugging Face:** the large MATSim files, such as the plans, the events, the
  network, the trips and the hourly link volumes, in
  [Jalalk1/tareek-examples-matsim](https://huggingface.co/datasets/Jalalk1/tareek-examples-matsim).
  The README of each example folder links to its Hugging Face folder.

The results saved in `data/` are enough to run steps 2, 3 and 7, and the
`--report` modes of steps 5 and 6, with no download. The other steps need the
link volumes in `data/links/`, which step 0 builds from two Hugging Face files
per region: `output_network.xml.gz` and `10.linkstats.txt.gz`. For example:

```bash
pip install -U huggingface_hub
hf download Jalalk1/tareek-examples-matsim --repo-type dataset --local-dir hf \
  madison-20261209/output_network.xml.gz madison-20261209/10.linkstats.txt.gz
python extract_links.py data/links madison=hf/madison-20261209
```

`data/regions.csv` lists the folder of every released region.

## Steps

Run from this folder, in this order.

| Step | Command | Reads | Writes |
|------|---------|-------|--------|
| 0 | `python extract_links.py data/links region=folder ...` (and `--all-links madison=folder`) | `output_network.xml.gz` and `10.linkstats.txt.gz` of each region | `data/links/<region>.parquet`: major links with hourly volumes |
| 1 | `python collect_runs.py` | the example folders next to `benchmark/` | `data/runs_all.csv`, `data/regions_all.csv`, `data/regions.csv`, `data/station_hours.csv`, `data/consistency.csv` |
| 2 | `python make_tables.py` | `data/*.csv` | `tables/numbers.tex`, `tab_regions.tex`, `tab_consistency.tex`, `tab_admission.tex` |
| 3 | `python make_figures.py` | `data/*.csv` | `figures/fig_counts.pdf` |
| 4 | `python make_maps.py` | `data/regions.csv`, `data/station_hours.csv`, `data/links/madison_all.parquet` | `figures/fig_scenario.pdf` |
| 5 | `python task_a.py` (`--report` rebuilds from the saved results without refitting) | `data/station_hours.csv`, `data/regions.csv`, `data/links/` | `data/task_a_*.csv`, `tables/tab_task_a.tex`, `tables/numbers_task_a.tex` |
| 6 | `python task_b.py` (`--report` rebuilds from the saved results) | `data/links/`, `data/regions.csv`, `data/station_hours.csv` | `data/task_b_*.csv`, `tables/tab_task_b.tex`, `tables/numbers_task_b.tex` |
| 7 | `python make_bench_figure.py` | `data/task_a_transfer.csv`, `data/task_a_curve.csv`, `data/task_b_b12.csv` | `figures/fig_bench.pdf` (both tasks) |

Tables and figures go to `results/tables/` and `results/figures/`. To write
them into a copy of the paper, set `TAREEK_BENCH_OUT` to the paper folder:

```bash
TAREEK_BENCH_OUT=/path/to/paper python make_tables.py
```

On a 4-core laptop, Task A takes about 11 minutes and Task B about
4 minutes.

## Which runs and regions are used

`common.py` holds the core settings of the campaign (`CORE`): a 10% sample,
32 threads, 160 GB heap, 10 iterations. A run enters only if all four match.
For a region with several matching runs, the latest folder is used.

All count measures use the hours `DAY_HOURS`, 6 AM to 10 PM. A region is
released (`data/regions.csv`) only if it meets the release rules in
`common.py`, measured over these hours: sim/obs between 0.8 and 1.1, station
CV at most 0.6, hourly r at least 0.75, at most 5% of agents stuck, and at
least 8 count sites. `data/regions_all.csv` keeps every campaign region with
the rules it missed. `EXCLUDE` in `common.py` removes a region by hand.

To add a region, run TAREEK with the settings in `CORE`, add the example
folder to this repository and its MATSim files to Hugging Face, and run the
steps again.

## Requirements

Python 3.10 or newer with `pandas numpy scipy matplotlib pyarrow
scikit-learn lightgbm geopandas`.

`make_tables.py` reads the Census county boundaries for county names. It
downloads them once to `data/cache/`, unless `TAREEK_COUNTY_SHP` points to a
local copy of `cb_2022_us_county_500k`.
