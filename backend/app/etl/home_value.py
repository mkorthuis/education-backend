"""
Home values by town and for the state, by month, from Zillow's Home Value Index (see home_value_config.yaml).

- town_home_value: each month's typical home value in a town. Zillow has none for the state's smallest places
  (Ellsworth, Hale's Location, Millsfield), and some months missing for a few others.
- state_home_value: the state's, for the months in the config

fetch() downloads Zillow's file of every U.S. city and keeps New Hampshire's rows, in whole dollars, in the assets.
Zillow revises past months in each new file, so a load of every year also deletes the months the file no longer has.
"""
import csv
import datetime
import logging
import os
import tempfile
import urllib.request
from typing import Dict, Iterable, List, Optional, Tuple

from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl.core import config_path, load_config, upsert_rows

logger = logging.getLogger("app.etl")

CONFIG = "home_value_config.yaml"
TOWN_TABLE, STATE_TABLE = "town_home_value", "state_home_value"
STATE = "NH"


def is_month(column: str) -> bool:
    """Whether a column of Zillow's file is a month: headed by its last day, 2026-11-30"""
    try:
        datetime.date.fromisoformat(column)
        return True
    except ValueError:
        return False


def keep_new_hampshire(source: str, destination: str) -> int:
    """Write New Hampshire's rows of Zillow's file of cities to `destination`: the place and each month's value, in
    whole dollars, by name. Returns how many places."""
    with open(source, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        months = [c for c in reader.fieldnames or [] if is_month(c)]
        if not months or not {"RegionName", "RegionType", "State"} <= set(reader.fieldnames):
            raise ValueError("Zillow's file has changed: expected RegionName, RegionType, State and a column for each month")
        rows = sorted(([r["RegionName"], *(str(round(float(r[m]))) if r[m] else "" for m in months)]
                       for r in reader if r["State"] == STATE and r["RegionType"] == "city"), key=lambda row: row[0])
    if not rows:
        raise ValueError(f"Zillow's file has no {STATE} rows")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([["place", *months], *rows])
    return len(rows)


def fetch() -> dict:
    """Download Zillow's file of cities (about 100 MB) and save New Hampshire's rows in the assets"""
    config = load_config(CONFIG)
    with tempfile.NamedTemporaryFile(suffix=".csv") as download:
        request = urllib.request.Request(config["source_url"], headers={"User-Agent": "nhfacts-etl"})
        with urllib.request.urlopen(request, timeout=300) as response:
            while chunk := response.read(1 << 20):
                download.write(chunk)
        download.flush()
        places = keep_new_hampshire(download.name, config_path(config["town_file"]))
    return {os.path.basename(config["town_file"]): places}


def read(config: dict, towns: Dict[str, int]) -> List[Tuple[int, datetime.date, int]]:
    """(town id, month, value) for each month a town has one. Every place in the file must be a town, or in the
    config's not_towns."""
    names, skip = config.get("town_names") or {}, set(config.get("not_towns") or [])
    rows, unknown = [], []
    with open(config_path(config["town_file"]), encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            place = row.pop("place")
            if place in skip:
                continue
            town_id = towns.get(names.get(place, place))
            if town_id is None:
                unknown.append(place)
                continue
            rows += [(town_id, datetime.date.fromisoformat(month), int(value)) for month, value in row.items() if value]
    if unknown:
        raise ValueError(f"Zillow's places {unknown} aren't site towns; map them in {CONFIG}'s town_names or list them in not_towns")
    return rows


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load every month in the file, or the months of the years given."""
    config = load_config(CONFIG)
    years = sorted(set(years)) if years else None
    towns = {name: id_ for id_, name in conn.execute(text("SELECT id, name FROM town")).all()}
    rows = [r for r in read(config, towns) if years is None or r[1].year in years]
    state = [(s["month"], s["value"], s["source_url"]) for s in config["state_values"] if years is None or s["month"].year in years]
    if not rows:
        raise ValueError(f"No home values for {years}")

    counts = {TOWN_TABLE: upsert_rows(conn, TOWN_TABLE, ("town_id_fk", "month", "value"), ("town_id_fk", "month"), rows),
              STATE_TABLE: upsert_rows(conn, STATE_TABLE, ("month", "value", "source_url"), ("month",), state)}
    if years is None:
        # Months an earlier file had and this one doesn't
        counts[TOWN_TABLE]["deleted"] = conn.execute(text(f"""
            DELETE FROM {TOWN_TABLE} t WHERE NOT EXISTS (
                SELECT 1 FROM unnest(CAST(:towns AS int[]), CAST(:months AS date[])) AS k(town, month)
                WHERE k.town = t.town_id_fk AND k.month = t.month)
        """), {"towns": [r[0] for r in rows], "months": [r[1] for r in rows]}).rowcount
    return counts
