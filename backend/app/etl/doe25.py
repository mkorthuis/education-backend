"""
Reading more from the DOE-25 workbooks than app/etl/finance.py loads: the blocks at the end of the form that work out or
break down what its lines already have. Each loader here gives the parser for its block.

Kept out of finance.py, whose cached forms are thrown away when its code changes.
"""
import os
from typing import Callable, Iterable, Iterator, Sequence, Tuple

import openpyxl
from sqlalchemy import text
from sqlalchemy.engine import Connection

from app.etl import finance
from app.etl.cache import cached, fingerprint
from app.etl.core import load_config

with open(__file__, "rb") as _source:
    READER_FINGERPRINT = fingerprint(_source.read(), openpyxl.__version__)


def parser_fingerprint(source_file: str) -> str:
    """The cache key for a loader's parsed blocks: a change to its file or to this one reads the forms again"""
    with open(source_file, "rb") as source:
        return fingerprint(source.read(), READER_FINGERPRINT)


def read_forms(conn: Connection, years: Sequence[int], namespace: str, key: str, parse: Callable[[Iterable[tuple]], object],
               max_col: int) -> Iterator[Tuple[int, str, object]]:
    """
    (form id, "District 2026", what `parse` makes of the form's rows) for every form of the years already in doe_form, in
    order of year and district; None in place of the last where the form's file isn't here. Parsed blocks are cached on
    disk, as reading the workbooks is nearly all of these loads. They're stored as JSON, so tuples come back as lists.
    """
    settings = load_config(finance.CONFIG)
    sheet_name = settings["file_settings"]["sheet_name"]
    forms = conn.execute(text("""
        SELECT f.id, f.year, d.name FROM doe_form f JOIN district d ON d.id = f.district_id_fk
        WHERE f.year = ANY(:years) ORDER BY f.year, d.id
    """), {"years": list(years)}).all()

    def read(path: str) -> dict:
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        try:
            return {"values": parse(workbook[sheet_name].iter_rows(max_col=max_col, values_only=True))}
        finally:
            workbook.close()

    for form_id, year, district in forms:
        path, label = finance.district_file(settings, district, year), f"{district} {year}"
        try:
            values = cached(namespace, path, key, lambda: read(path))["values"] if os.path.exists(path) else None
        except ValueError as e:
            raise ValueError(f"{label}: {e}") from e
        yield form_id, label, values
