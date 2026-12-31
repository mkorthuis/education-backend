"""
Village district tax rates by town and tax year, from NH DRA (see village_tax_config.yaml).

town_village_tax_rate: each district's rate per $1,000 of assessed value in a town, on top of the town's own rates in
town_property_tax. Only property inside the district pays it. Rates of zero are kept, as DRA lists them.
"""
import csv
import logging
from collections import Counter
from datetime import date
from typing import Dict, Iterable, List, Optional, Tuple

from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl.core import config_path, configured_years, load_config, replace_rows

logger = logging.getLogger("app.etl")

CONFIG = "village_tax_config.yaml"
TABLE = "town_village_tax_rate"
COLUMNS = ("town_id_fk", "tax_year", "name", "dra_name", "rate", "apportioned", "date_rate_set")


def read(config: dict, towns: Dict[str, int], years: Iterable[int]) -> List[Tuple[int, int, str, str, float, bool, date]]:
    """The file's rows for the years, in COLUMNS' order. Every town in it must be the site's, with each district once a year."""
    names, years = config.get("names") or {}, set(years)
    with open(config_path(config["file"]), encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if int(r["tax_year"]) in years]
    unknown = sorted({r["town"] for r in rows} - set(towns))
    if unknown:
        raise ValueError(f"Village tax rates: {unknown} aren't site towns")
    repeated = [key for key, n in Counter((r["tax_year"], r["town"], r["dra_name"]) for r in rows).items() if n > 1]
    if repeated:
        raise ValueError(f"Village tax rates: districts more than once in a year: {repeated[:5]}")
    return [(towns[r["town"]], int(r["tax_year"]), names.get(r["dra_name"], r["dra_name"]), r["dra_name"], float(r["rate"]),
             r["apportioned"] == "yes", date.fromisoformat(r["date_rate_set"])) for r in rows]


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the given tax years (default: every configured one), in place of what's there for them."""
    config = load_config(CONFIG)
    years = configured_years(config, years)
    towns = {name: id_ for id_, name in conn.execute(text("SELECT id, name FROM town")).all()}
    rows = read(config, towns, years)
    return {TABLE: replace_rows(conn, TABLE, COLUMNS, rows, "tax_year = ANY(:years)", {"years": years})}
