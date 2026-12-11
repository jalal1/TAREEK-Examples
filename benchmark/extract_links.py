"""Extract hourly link volumes of the major road network from each run.

Runs where the full MATSim outputs are: a region folder downloaded from the
Hugging Face dataset, or a TAREEK run folder. Needs pandas and pyarrow. For
every run it reads

  output_network.xml.gz   link attributes and node coordinates
                          (a TAREEK run folder also has output_links.csv.gz,
                          which gives the same values and is used if present)
  10.linkstats.txt.gz     hourly volumes (HRSh-(h+1)avg); in a TAREEK run
                          folder it is ITERS/it.10/10.linkstats.txt.gz

from <exp>/ itself (download) or from <exp>/output/ (TAREEK run folder).

and writes one Parquet file per region with the car links of the major road
network (OpenStreetMap class motorway, trunk, primary, secondary, and their
ramps) and their 24 hourly volumes, scaled from the 10% sample to the full
population. The linkstats "avg" value is MATSim's mean over the last
iterations, the same averaging MATSim uses for its count comparison.

Usage:
  python extract_links.py OUT_DIR region=exp_dir [region=exp_dir ...]
  add --all-links to keep every car link (large; used for one map figure)
"""
import gzip
import sys
import xml.etree.ElementTree as ET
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


def read_network_xml(path: Path) -> pd.DataFrame:
    """Links of a MATSim network file, with the coordinates of both end nodes."""
    nodes, rows, cur = {}, [], None
    with gzip.open(path, "rb") as f:
        for ev, el in ET.iterparse(f, events=("start", "end")):
            if ev == "start":
                if el.tag == "link":
                    a = el.attrib
                    cur = {"link": a["id"], "from_node": a["from"], "to_node": a["to"],
                           "length": float(a["length"]), "freespeed": float(a["freespeed"]),
                           "capacity": float(a["capacity"]),
                           "lanes": float(a.get("permlanes", "nan")),
                           "modes": a.get("modes", ""), "highway": None}
                continue
            if el.tag == "node":
                nodes[el.attrib["id"]] = (float(el.attrib["x"]), float(el.attrib["y"]))
                el.clear()
            elif el.tag == "attribute" and cur is not None \
                    and el.attrib.get("name") == "osm:way:highway":
                cur["highway"] = el.text
            elif el.tag == "link":
                rows.append(cur)
                cur = None
                el.clear()
    df = pd.DataFrame(rows)
    xy0 = df.from_node.map(nodes)
    xy1 = df.to_node.map(nodes)
    df["x0"], df["y0"] = xy0.str[0], xy0.str[1]
    df["x1"], df["y1"] = xy1.str[0], xy1.str[1]
    return df


def read_links(exp: Path) -> pd.DataFrame:
    """Link table with end coordinates, from output_links.csv.gz or the network file."""
    csv = out_dir(exp) / "output_links.csv.gz"
    if not csv.exists():
        return read_network_xml(out_dir(exp) / "output_network.xml.gz")
    links = pd.read_csv(csv, sep=";",
                        usecols=["link", "from_node", "to_node", "length",
                                 "freespeed", "capacity", "lanes", "modes",
                                 "osm:way:highway", "geometry"],
                        dtype={"link": str, "from_node": str, "to_node": str})
    links = links.rename(columns={"osm:way:highway": "highway"})
    ends = endpoints(links.geometry.reset_index(drop=True))
    return pd.concat([links.drop(columns="geometry").reset_index(drop=True), ends], axis=1)


def linkstats_path(exp: Path) -> Path:
    p = out_dir(exp) / "ITERS" / "it.10" / "10.linkstats.txt.gz"
    return p if p.exists() else out_dir(exp) / "10.linkstats.txt.gz"


def extract(region: str, exp: Path, out: Path, all_links: bool) -> None:
    links = read_links(exp)
    links = links[links.modes.fillna("").str.contains("car")]
    if not all_links:
        links = links[links.highway.isin(MAJOR)]
    hrs = [f"HRS{h}-{h + 1}avg" for h in range(24)]
    ls = pd.read_csv(linkstats_path(exp),
                     sep="\t", usecols=["LINK"] + hrs, dtype={"LINK": str})
    ls[hrs] = (ls[hrs] * SCALE).astype(np.float32)
    ls.columns = ["link"] + [f"h{h:02d}" for h in range(24)]
    df = links.merge(ls, on="link", how="left")
    df[[f"h{h:02d}" for h in range(24)]] = df[[f"h{h:02d}" for h in range(24)]].fillna(0)
    df = df.drop(columns="modes").reset_index(drop=True)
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
