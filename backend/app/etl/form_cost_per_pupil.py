"""
Cost per pupil from the end of each district's DOE-25 form (see form_cost_per_pupil_config.yaml).

The form's last block works it out: current expenditures, less food service revenue, transportation and tuition,
equipment and summer school ("supplmt"), over average daily membership, then any adjustment the state makes to the
cost or the membership. This reads its last line, "Adjusted Cost per Pupil", for elementary, middle, high and all
grades, and the membership it's divided by. The forms are the ones app/etl/finance.py loads, which come first.
"""
import logging
import os
from collections import Counter
from typing import Iterable, List, Optional

import openpyxl
from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl import finance
from app.etl.cache import cached, fingerprint
from app.etl.core import configured_years, load_config, upsert_rows

logger = logging.getLogger("app.etl")

CONFIG = "form_cost_per_pupil_config.yaml"
TABLE = "form_cost_per_pupil"
LEVELS = ("elementary", "middle", "high", "total")
COLUMNS = ("doe_form_id_fk", *LEVELS, *(f"adm_{level}" for level in LEVELS))
# The block's heading, and its columns F to I: elementary, middle or junior high, high, total
HEADING, FIRST_LEVEL_COLUMN = "PER PUPIL COST", 5

with open(__file__, "rb") as _source:
    PARSER_FINGERPRINT = fingerprint(_source.read(), openpyxl.__version__)


def _numbers(row: tuple) -> List[Optional[float]]:
    """A line's four values; None for a blank or zero, a level the district doesn't have"""
    cells = list(row[FIRST_LEVEL_COLUMN:FIRST_LEVEL_COLUMN + len(LEVELS)])
    cells += [None] * (len(LEVELS) - len(cells))
    return [float(c) if isinstance(c, (int, float)) and c else None for c in cells]


def parse(rows: Iterable[tuple]) -> Optional[List[Optional[float]]]:
    """The four costs per pupil and the four memberships, from the form's rows; None without a total of each"""
    found, started = {}, False
    for row in rows:
        title = " ".join(str(row[0]).split()).lower() if row and row[0] is not None else ""
        if title == HEADING.lower():
            started = True
        elif started and title and title not in found:
            found[title] = _numbers(row)
    cost, adm = found.get("adjusted cost per pupil"), found.get("ave daily membership")
    if not cost or not adm or cost[-1] is None or adm[-1] is None:
        return None
    # The state's adjustment to membership is to the total alone
    adjustment = (found.get("adjustment to adm") or [None])[-1] or 0
    return [*(round(c, 2) if c is not None else None for c in cost), *adm[:-1], round(adm[-1] + adjustment, 2)]


def read_form(path: str, sheet_name: str) -> Optional[List[Optional[float]]]:
    """parse() a workbook, cached on disk: reading them is all of this load"""
    def compute():
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        try:
            return {"values": parse(workbook[sheet_name].iter_rows(max_col=FIRST_LEVEL_COLUMN + len(LEVELS), values_only=True))}
        finally:
            workbook.close()
    return cached("form_cost_per_pupil", path, PARSER_FINGERPRINT, compute)["values"]


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the given years (default: every configured year) of the forms already in doe_form."""
    settings = load_config(finance.CONFIG)
    years = configured_years(load_config(CONFIG), years)
    forms = conn.execute(text("""
        SELECT f.id, f.year, d.name FROM doe_form f JOIN district d ON d.id = f.district_id_fk
        WHERE f.year = ANY(:years) ORDER BY f.year, d.id
    """), {"years": years}).all()
    rows, skipped = [], Counter()
    for form_id, year, district in forms:
        path = finance.district_file(settings, district, year)
        values = read_form(path, settings["file_settings"]["sheet_name"]) if os.path.exists(path) else None
        if values is None:
            skipped[f"{district} {year}"] += 1
        else:
            rows.append((form_id, *values))
    if not rows:
        raise ValueError(f"No cost per pupil in the DOE-25 forms for {years}; load the finance dataset first")
    if skipped:
        logger.warning(f"DOE-25 forms without a cost per pupil: {sorted(skipped)}")
    counts = {TABLE: upsert_rows(conn, TABLE, COLUMNS, COLUMNS[:1], rows)}
    counts[TABLE]["deleted"] = conn.execute(text(f"""
        DELETE FROM {TABLE} t USING doe_form f
        WHERE f.id = t.doe_form_id_fk AND f.year = ANY(:years) AND NOT t.doe_form_id_fk = ANY(:ids)
    """), {"years": years, "ids": [r[0] for r in rows]}).rowcount
    return counts
