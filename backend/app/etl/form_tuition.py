"""
Tuition each district pays to other districts and schools, from its DOE-25 form (see form_tuition_config.yaml).

form_tuition_paid: a row for each program (regular, special, vocational) and kind of school paid, where there is any.
The amounts are also in the form's expenditure lines, under the program's instruction: this says how much of those is
tuition. The forms are the ones app/etl/finance.py loads, which come first.
"""
import logging
import os
import re
from collections import Counter
from typing import Iterable, List, Optional, Tuple

import openpyxl
from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl import finance
from app.etl.cache import cached, fingerprint
from app.etl.core import configured_years, load_config, replace_rows

logger = logging.getLogger("app.etl")

CONFIG = "form_tuition_config.yaml"
TABLE = "form_tuition_paid"
COLUMNS = ("doe_form_id_fk", "program", "paid_to", "amount")
LINE = re.compile(r"^(Regular|Special|Vocational) Program Tuition to (.+?) ?\*?$")
# The form's names for who is paid, however it writes "and". An LEA is a school district; the academies are private schools
# that serve as towns' public high schools (Pinkerton), on a line with joint maintenance agreements between districts.
PAID_TO = {"LEAs within NH": "nh_district", "LEAs outside NH": "out_of_state_district",
           "Public Academies/JMA": "academy", "Private and Other Schools": "private_or_other"}
# Columns F to I: elementary, middle or junior high, high, total
LEVELS = slice(5, 8)
TOTAL = 8

with open(__file__, "rb") as _source:
    PARSER_FINGERPRINT = fingerprint(_source.read(), openpyxl.__version__)


def _number(row: tuple, column: int) -> float:
    return float(row[column]) if len(row) > column and isinstance(row[column], (int, float)) else 0.0


def parse(rows: Iterable[tuple]) -> List[Tuple[str, str, float]]:
    """(program, who is paid, amount) for each line with any. The levels must add up to the line's total."""
    found = []
    for row in rows:
        match = LINE.match(" ".join(str(row[0]).split())) if row and row[0] is not None else None
        if not match:
            continue
        paid_to = PAID_TO.get(match[2].replace(" & ", " and "))
        if paid_to is None:
            raise ValueError(f"DOE-25 tuition line to {match[2]!r}, which isn't in PAID_TO")
        total, levels = _number(row, TOTAL), sum(_number(row, c) for c in range(LEVELS.start, LEVELS.stop))
        if abs(total - levels) > 1:
            raise ValueError(f"DOE-25 {row[0]!r}: its levels add up to {levels:,.2f}, not its total of {total:,.2f}")
        if total:
            found.append((match[1].lower(), paid_to, round(total, 2)))
    return found


def read_form(path: str, sheet_name: str) -> List[Tuple[str, str, float]]:
    """parse() a workbook, cached on disk: reading them is all of this load"""
    def compute():
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        try:
            return {"values": parse(workbook[sheet_name].iter_rows(max_col=TOTAL + 1, values_only=True))}
        finally:
            workbook.close()
    return [tuple(value) for value in cached("form_tuition", path, PARSER_FINGERPRINT, compute)["values"]]


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the given years (default: every configured year) of the forms already in doe_form, in place of what's there."""
    settings = load_config(finance.CONFIG)
    years = configured_years(load_config(CONFIG), years)
    forms = conn.execute(text("""
        SELECT f.id, f.year, d.name FROM doe_form f JOIN district d ON d.id = f.district_id_fk
        WHERE f.year = ANY(:years) ORDER BY f.year, d.id
    """), {"years": years}).all()
    rows, missing = [], Counter()
    for form_id, year, district in forms:
        path = finance.district_file(settings, district, year)
        if not os.path.exists(path):
            missing[f"{district} {year}"] += 1
            continue
        try:
            rows += [(form_id, *line) for line in read_form(path, settings["file_settings"]["sheet_name"])]
        except ValueError as e:
            raise ValueError(f"{district} {year}: {e}") from e
    if not rows:
        raise ValueError(f"No tuition in the DOE-25 forms for {years}; load the finance dataset first")
    if missing:
        logger.warning(f"DOE-25 forms loaded without a file here: {sorted(missing)}")
    return {TABLE: replace_rows(conn, TABLE, COLUMNS, rows,
                                "doe_form_id_fk IN (SELECT id FROM doe_form WHERE year = ANY(:years))", {"years": years})}
