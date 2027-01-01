"""
Notes about districts' spending that their DOE-25 reports can't give, written by hand with their sources (see
spending_notes_config.yaml).

district_spending_note: a sentence to show with a year's report, or where a district's tuition students go.
"""
import csv
from collections import Counter
from datetime import date
from typing import Dict, Iterable, List, Optional, Tuple

from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl.core import config_path, load_config, replace_rows

CONFIG = "spending_notes_config.yaml"
TABLE = "district_spending_note"
COLUMNS = ("district_id_fk", "kind", "year", "text", "source", "date_checked")
NOTE, TUITION = "note", "tuition"


def read(config: dict, districts: Dict[int, str]) -> List[Tuple[int, str, int, str, str, date]]:
    """The file's rows, in COLUMNS' order, after checking each"""
    with open(config_path(config["file"]), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    problems = []
    for r in rows:
        where = f"{r['district']} {r['kind']} {r['year']}"
        if districts.get(int(r["district_id"])) != r["district"]:
            problems.append(f"{where}: district {r['district_id']} is {districts.get(int(r['district_id']))!r}")
        if r["kind"] not in (NOTE, TUITION):
            problems.append(f"{where}: kind must be {NOTE} or {TUITION}")
        # A note is a sentence; where tuition goes is the end of one, which the page finishes
        if not r["text"].strip() or r["text"].endswith(".") != (r["kind"] == NOTE):
            problems.append(f"{where}: a note ends with a period, and where tuition goes doesn't")
        if not r["source"].strip():
            problems.append(f"{where}: no source")
    problems += [f"{key}: more than once" for key, n in Counter(
        (r["district"], r["kind"], r["year"], r["text"] if r["kind"] == NOTE else "") for r in rows).items() if n > 1]
    if problems:
        raise ValueError(f"Spending notes: {len(problems)} rows don't check: {problems[:5]}")
    return [(int(r["district_id"]), r["kind"], int(r["year"]), r["text"].strip(), r["source"].strip(), date.fromisoformat(r["checked"]))
            for r in rows]


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the file, or its rows for the years given, in place of what's there."""
    districts = {id_: name for id_, name in conn.execute(text("SELECT id, name FROM district")).all()}
    rows = read(load_config(CONFIG), districts)
    if years is None:
        return {TABLE: replace_rows(conn, TABLE, COLUMNS, rows, "TRUE", {})}
    years = sorted(set(years))
    return {TABLE: replace_rows(conn, TABLE, COLUMNS, [r for r in rows if r[2] in years], "year = ANY(:years)", {"years": years})}
