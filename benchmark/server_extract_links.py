"""Extract hourly link volumes of the major road network from each run.

Runs where the full MATSim outputs are: a TAREEK run folder on the server, or
a region folder downloaded from the Hugging Face dataset. Needs pandas and
pyarrow. For every run it reads

  output_links.csv.gz                link attributes and geometry
  ITERS/it.10/10.linkstats.txt.gz    hourly volumes (HRSh-(h+1)avg)

from <exp>/output/ (TAREEK run folder) or from <exp>/ itself (download).

and writes one Parquet file per region with the car links of the major road
network (OpenStreetMap class motorway, trunk, primary, secondary, and their
ramps) and their 24 hourly volumes, scaled from the 10% sample to the full
population. The linkstats "avg" value is MATSim's mean over the last
iterations, the same averaging MATSim uses for its count comparison.

Usage:
  python server_extract_links.py OUT_DIR region=exp_dir [region=exp_dir ...]
  add --all-links to keep every car link (large; used for one map figure)
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SCALE = 10.0  # 10% sample -> full population
MAJOR = {"motorway", "trunk", "primary", "secondary",
         "motorway_link", "trunk_link", "primary_link", "secondary_link"}


def out_dir(exp: Path) -> Path:
    """MATSim output folder: <exp>/output in a TAREEK run, else <exp> itself."""
    return exp / "output" if (exp / "output").is_dir() else exp


def endpoints(geom: pd.Series) -> pd.DataFrame:
    """First and last coordinate of a WKT LINESTRING (projected metres)."""
    inner = geom.str.extract(r"LINESTRING\s*\((.*)\)")[0].fillna("")
    first = inner.str.split(",").str[0].str.strip().str.split(r"\s+", expand=True)
    last = inner.str.split(",").str[-1].str.strip().str.split(r"\s+", expand=True)
    return pd.DataFrame({"x0": pd.to_numeric(first[0], errors="coerce"),
                         "y0": pd.to_numeric(first[1], errors="coerce"),
                         "x1": pd.to_numeric(last[0], errors="coerce"),
                         "y1": pd.to_numeric(last[1], errors="coerce")})


def extract(region: str, exp: Path, out: Path, all_links: bool) -> None:
    links = pd.read_csv(out_dir(exp) / "output_links.csv.gz", sep=";",
                        usecols=["link", "from_node", "to_node", "length",
                                 "freespeed", "capacity", "lanes", "modes",
                                 "osm:way:highway", "geometry"],
                        dtype={"link": str, "from_node": str, "to_node": str})
    links = links.rename(columns={"osm:way:highway": "highway"})
    links = links[links.modes.fillna("").str.contains("car")]
    if not all_links:
        links = links[links.highway.isin(MAJOR)]
    hrs = [f"HRS{h}-{h + 1}avg" for h in range(24)]
    ls = pd.read_csv(out_dir(exp) / "ITERS" / "it.10" / "10.linkstats.txt.gz",
                     sep="\t", usecols=["LINK"] + hrs, dtype={"LINK": str})
    ls[hrs] = (ls[hrs] * SCALE).astype(np.float32)
    ls.columns = ["link"] + [f"h{h:02d}" for h in range(24)]
    df = links.merge(ls, on="link", how="left")
    df[[f"h{h:02d}" for h in range(24)]] = df[[f"h{h:02d}" for h in range(24)]].fillna(0)
    df = pd.concat([df.drop(columns=["geometry", "modes"]).reset_index(drop=True),
                    endpoints(df.geometry.reset_index(drop=True))], axis=1)
    df.insert(0, "region", region)
    name = f"{region}{'_all' if all_links else ''}.parquet"
    df.to_parquet(out / name, index=False)
    print(region, len(df), "links ->", out / name, flush=True)


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    all_links = "--all-links" in sys.argv
    out = Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    for pair in args[1:]:
        region, exp = pair.split("=", 1)
        extract(region, Path(exp), out, all_links)


if __name__ == "__main__":
    main()
