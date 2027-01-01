"""
Cost per pupil from the end of each district's DOE-25 form (see doe_form_cost_per_pupil_config.yaml).

The form's last block works it out: current expenditures, less food service revenue, transportation and tuition,
equipment and summer school ("supplmt"), over average daily membership, then any adjustment the state makes to the
cost or the membership. This reads its last line, "Adjusted Cost per Pupil", for elementary, middle, high and all
grades, and the total membership it's divided by; each level's is in doe_form_adm. The forms are the ones
app/etl/finance.py loads, which come first.
"""
import logging
from typing import Iterable, List, Optional

from sqlalchemy.engine import Connection

from app.etl import finance
from app.etl.core import configured_years, load_config, upsert_rows
from app.etl.doe25 import parser_fingerprint, read_forms

logger = logging.getLogger("app.etl")

CONFIG = "doe_form_cost_per_pupil_config.yaml"
TABLE = "doe_form_cost_per_pupil"
LEVELS = ("elementary", "middle", "high", "total")
COLUMNS = ("doe_form_id_fk", *LEVELS, "adm_total")
# The block's heading, and its columns F to I: elementary, middle or junior high, high, total
HEADING, FIRST_LEVEL_COLUMN = "PER PUPIL COST", 5

PARSER_FINGERPRINT = parser_fingerprint(__file__)


def _numbers(row: tuple) -> List[Optional[float]]:
    """A line's four values; None for a blank or zero, a level the district doesn't have"""
    cells = list(row[FIRST_LEVEL_COLUMN:FIRST_LEVEL_COLUMN + len(LEVELS)])
    cells += [None] * (len(LEVELS) - len(cells))
    return [float(c) if isinstance(c, (int, float)) and c else None for c in cells]


def parse(rows: Iterable[tuple]) -> Optional[List[Optional[float]]]:
    """The four costs per pupil and the total membership, from the form's rows; None without a total of each"""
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
    # The state's adjustment to membership is to the total alone, so it isn't always doe_form_adm's total
    adjustment = (found.get("adjustment to adm") or [None])[-1] or 0
    return [*(round(c, 2) if c is not None else None for c in cost), round(adm[-1] + adjustment, 2)]


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load the given years (default: every configured year) of the forms already in doe_form."""
    years = configured_years(load_config(CONFIG), years)
    forms = list(read_forms(conn, years, TABLE, PARSER_FINGERPRINT, parse, FIRST_LEVEL_COLUMN + len(LEVELS)))
    rows = [(form_id, *values) for form_id, _, values in forms if values is not None]
    if not rows:
        raise ValueError(f"No cost per pupil in the DOE-25 forms for {years}; load the finance dataset first")
    skipped = sorted(label for _, label, values in forms if values is None)
    if skipped:
        logger.warning(f"DOE-25 forms without a cost per pupil: {skipped}")
    counts = {TABLE: upsert_rows(conn, TABLE, COLUMNS, COLUMNS[:1], rows)}
    counts[TABLE]["deleted"] = finance.delete_other_rows(conn, TABLE, COLUMNS[:1], rows, [form_id for form_id, _, _ in forms])
    return counts
