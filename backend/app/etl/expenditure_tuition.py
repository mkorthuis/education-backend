"""
Tuition each district pays to other districts and schools, from its DOE-25 form (see expenditure_tuition_config.yaml).

expenditure_tuition: a row for each program (regular, special, vocational) and kind of school paid, where there is any.
The amounts are also in the form's expenditure lines, under the program's instruction: this says how much of those is
tuition. The forms are the ones app/etl/finance.py loads, which come first.
"""
import logging
import re
from typing import Iterable, List, Optional, Tuple

from sqlalchemy.engine import Connection

from app.etl.core import configured_years, load_config, replace_rows
from app.etl.doe25 import parser_fingerprint, read_forms

logger = logging.getLogger("app.etl")

CONFIG = "expenditure_tuition_config.yaml"
TABLE = "expenditure_tuition"
COLUMNS = ("doe_form_id_fk", "program", "paid_to", "amount")
LINE = re.compile(r"^(Regular|Special|Vocational) Program Tuition to (.+?) ?\*?$")
# The form's names for who is paid, however it writes "and". An LEA is a school district; the academies are private schools
# that serve as towns' public high schools (Pinkerton), on a line with joint maintenance agreements between districts.
PAID_TO = {"LEAs within NH": "nh_district", "LEAs outside NH": "out_of_state_district",
           "Public Academies/JMA": "academy", "Private and Other Schools": "private_or_other"}
# Columns F to I: elementary, middle or junior high, high, total
LEVELS = slice(5, 8)
TOTAL = 8

PARSER_FINGERPRINT = parser_fingerprint(__file__)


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


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the given years (default: every configured year) of the forms already in doe_form, in place of what's there."""
    years = configured_years(load_config(CONFIG), years)
    forms = list(read_forms(conn, years, TABLE, PARSER_FINGERPRINT, parse, TOTAL + 1))
    rows = [(form_id, *line) for form_id, _, lines in forms for line in lines or []]
    if not rows:
        raise ValueError(f"No tuition in the DOE-25 forms for {years}; load the finance dataset first")
    missing = sorted(label for _, label, lines in forms if lines is None)
    if missing:
        logger.warning(f"DOE-25 forms loaded without a file here: {missing}")
    return {TABLE: replace_rows(conn, TABLE, COLUMNS, rows,
                                "doe_form_id_fk IN (SELECT id FROM doe_form WHERE year = ANY(:years))", {"years": years})}
