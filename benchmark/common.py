"""Shared settings for the TAREEK-Bench scripts.

The scripts live in the benchmark/ folder of the TAREEK-Examples repository
and read the example folders next to it (one folder per run). They select the
paper-campaign runs (fixed core settings), write tidy CSV files to data/, and
build the tables and figures from those CSV files only.

Tables and figures go to results/ by default. To write them straight into a
copy of the paper, set the environment variable TAREEK_BENCH_OUT to the paper
folder (the scripts then write to <folder>/tables and <folder>/figures).

Run order: see README.md.
"""
import os
from pathlib import Path

import pandas as pd

BENCH_DIR = Path(__file__).resolve().parent
DATA_DIR = BENCH_DIR / "data"
OUT_DIR = Path(os.environ.get("TAREEK_BENCH_OUT", BENCH_DIR / "results"))
TABLE_DIR = OUT_DIR / "tables"
FIG_DIR = OUT_DIR / "figures"
for _d in (DATA_DIR, TABLE_DIR, FIG_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# The TAREEK-Examples repository (one folder per run): the parent folder.
EXAMPLES_DIR = BENCH_DIR.parent

# Core settings that every paper run must share (the paper campaign).
# Demand level, counties and transit seeds may differ by region.
CORE = {
    "scaling_factor": 0.10,   # population sample share
    "threads": 32,            # MATSim threads (config.xml)
    "heap_gb": 160,           # JVM heap
    "iterations": 10,
}

# Hours used for every count measure: 6 AM to 10 PM (hours 6..21, inclusive),
# which carry about 89% of the observed daily traffic.
DAY_HOURS = (6, 21)

# Release rules for v1.0. A region is released only if it meets all of them,
# measured over DAY_HOURS.
SIM_OBS_LO, SIM_OBS_HI = 0.80, 1.10   # total simulated / observed volume
CV_MAX = 0.60          # spread of the per-station sim/obs ratio
R_MIN = 0.75           # Pearson r of hourly station volumes
STUCK_MAX_PCT = 5.0    # agents stuck at the end of the day (gridlock test)
MIN_SITES = 8          # matched count sites
# Demand levels K run with the campaign settings before the released one, from
# the campaign log. A region not listed here was run once, at its released K.
K_TRIED = {"atlanta": [1.15, 1.50]}

# Census cartographic county boundaries, for the county names of the
# admission table. make_tables.py downloads them once to data/cache/; a local
# copy can be given with TAREEK_COUNTY_SHP.
COUNTY_URL = "https://www2.census.gov/geo/tiger/GENZ2022/shp/cb_2022_us_county_500k.zip"
COUNTY_SHP = Path(os.environ.get("TAREEK_COUNTY_SHP",
                                 DATA_DIR / "cache" / "cb_2022_us_county_500k.zip"))

# Regions left out by hand, with the reason (in addition to the rules above).
EXCLUDE = {}

# Display names, in the order used by every table and figure is by residents.
REGION_NAMES = {
    "atlanta": "Atlanta, GA",
    "birmingham": "Birmingham, AL",
    "chicago": "Chicago, IL",
    "dallasfortworth": "Dallas--Fort Worth, TX",
    "denver": "Denver, CO",
    "houston": "Houston, TX",
    "losangeles": "Los Angeles, CA",
    "madison": "Madison, WI",
    "miami": "Miami, FL",
    "newyork": "New York, NY--NJ",
    "phoenix": "Phoenix, AZ",
    "portland": "Portland, OR",
    "seattle": "Seattle, WA",
    "twincities": "Twin Cities, MN--WI",
    "washingtondc": "Washington, DC",
}
SHORT_NAMES = {
    "atlanta": "ATL", "birmingham": "BHM", "chicago": "CHI",
    "dallasfortworth": "DFW", "denver": "DEN", "houston": "HOU",
    "losangeles": "LA", "madison": "MSN", "miami": "MIA", "newyork": "NYC",
    "phoenix": "PHX", "portland": "PDX", "seattle": "SEA",
    "twincities": "MSP", "washingtondc": "DC",
}

# Time blocks used in the count checks (hours of the day, inclusive).
TIME_BLOCKS = {"morning": (6, 9), "midday": (10, 15), "evening": (16, 21)}


def site_of(station_base: pd.Series) -> pd.Series:
    """Site of each station. A station split over two parallel roadways gets a
    second part named '<base>-p2'; both parts belong to the same site."""
    return station_base.astype(str).str.replace(r"-p\d+$", "", regex=True)


def region_key(folder_name: str) -> str:
    """'twincities-20261209' -> 'twincities'."""
    return folder_name.rsplit("-", 1)[0]


def fsystem_class(code) -> int | None:
    """Leading digit of an FHWA functional-system code ('3U' -> 3)."""
    s = str(code).strip()
    return int(s[0]) if s[:1].isdigit() else None


FSYSTEM_LABEL = {1: "Interstate", 2: "Freeway/expressway",
                 3: "Principal arterial", 4: "Minor arterial",
                 5: "Major collector", 6: "Minor collector", 7: "Local"}
