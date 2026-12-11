# TAREEK-Bench: scripts

These scripts build the TAREEK-Bench dataset tables, the quality report and
the two benchmark tasks from the example folders of this repository. They
rebuild every number, table and figure of the TAREEK-Bench paper.

Each step reads only the files that the step before wrote. A new region or a
new run therefore changes no text by hand.

## Steps

Run from this folder, in this order.

| Step | Command | Reads | Writes |
|------|---------|-------|--------|
| 0 | `python server_extract_links.py data/links region=folder ...` (and `--all-links madison=folder`) | full MATSim outputs of each region (TAREEK run folder or Hugging Face download) | `data/links/<region>.parquet`: major links with hourly volumes |
| 1 | `python collect_runs.py` | the example folders next to `benchmark/` | `data/runs_all.csv`, `data/regions_all.csv`, `data/regions.csv`, `data/station_hours.csv`, `data/consistency.csv` |
| 2 | `python make_tables.py` | `data/*.csv` | `tables/numbers.tex`, `tab_regions.tex`, `tab_consistency.tex`, `tab_admission.tex` |
| 3 | `python make_figures.py` | `data/*.csv` | `figures/fig_counts.pdf` |
| 4 | `python make_maps.py` | `data/regions.csv`, `data/station_hours.csv`, `data/links/madison_all.parquet` | `figures/fig_scenario.pdf` |
| 5 | `python task_a.py` (`--report` rebuilds from the saved results without refitting) | `data/station_hours.csv`, `data/regions.csv`, `data/links/` | `data/task_a_*.csv`, `tables/tab_task_a.tex`, `tables/numbers_task_a.tex` |
| 6 | `bash run_task_b_server.sh PYTHON` (`python task_b.py --report` rebuilds from the saved results) | `data/links/`, `data/regions.csv`, `data/station_hours.csv` | `data/task_b_*.csv`, `tables/tab_task_b.tex`, `tables/numbers_task_b.tex` |
| 7 | `python make_bench_figure.py` | `data/task_a_transfer.csv`, `data/task_a_curve.csv`, `data/task_b_b12.csv` | `figures/fig_bench.pdf` (both tasks) |

Tables and figures go to `results/tables/` and `results/figures/`. To write
them into a copy of the paper, set `TAREEK_BENCH_OUT` to the paper folder:

```bash
TAREEK_BENCH_OUT=/path/to/paper python make_tables.py
```

The saved results in `data/` are enough to run steps 2, 3 and 7 and the
`--report` modes of steps 5 and 6 without any download. Steps 0, 4, 5 (full)
and 6 (full) need `data/links/`. These files are too large for this
repository; step 0 rebuilds them from the MATSim outputs on Hugging Face
(`output_links.csv.gz` and `ITERS/it.10/10.linkstats.txt.gz` of each region).

Task A takes about 11 minutes on a 4-core laptop. Task B runs one process per
region; with 6 threads each it took about 40 minutes on a 32-core server.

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
folder to this repository, and run the steps again.

## Requirements

Python 3.10 or newer with `pandas numpy scipy matplotlib pyarrow
scikit-learn lightgbm geopandas`. Task B also needs `torch` (CPU is enough).

`make_tables.py` reads the Census county boundaries for county names. It
downloads them from the Census site unless `TAREEK_COUNTY_SHP` points to a
local copy of `cb_2022_us_county_500k`.

## Code that the paper does not use

`task_b.py` also has two graph neural network baselines (G1, G2) and a
transfer setting (B2). They are not tuned yet, and `SHOW` in `task_b.py`
leaves them out of the table.
