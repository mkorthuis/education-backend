"""
New Hampshire's General Fund and Education Trust Fund revenue by source (see state_revenue_config.yaml):

- state_revenue_source: each source, how it grows (by a tax rate, by sales alone, or not at all), its rate
  and base as of the config's `rates_as_of`, the law that sets it, the state's percent of any increase where
  the law shares it with others, and where the rate was read
- state_revenue: each source's revenue in a fiscal year, split between the two funds where the state
  reports it, what the rate raised before others' shares (rate_base_total, where it differs), its status
  (actual, unaudited, budget or estimate) and where it was read

Every file is checked before anything is written: each revenue row's source must be listed, a row's two
funds must add up to its total, and each configured year's rows must add up to the report's own total.
"""
import logging
from typing import Iterable, List, Optional

import pandas as pd
from sqlalchemy.engine import Connection

from app.etl.core import config_path, load_config, upsert_rows

logger = logging.getLogger("app.etl")

CONFIG = "state_revenue_config.yaml"
KINDS = ("rate", "volume", "fixed")
STATUSES = ("actual", "unaudited", "budget", "estimate")
RATE_UNITS = ("percent", "dollars_per_pack", "dollars_per_100", "dollars_per_1000", "dollars_per_gallon")
# A row's funds and the report's totals are whole dollars, or rounded to the thousand in some reports
TOLERANCE = 1000


def _text(value) -> Optional[str]:
    return None if value is None or pd.isna(value) or not str(value).strip() else str(value).strip()


def _amount(value) -> Optional[float]:
    return None if value is None or pd.isna(value) or str(value).strip() == "" else float(value)


def parse_sources(df: pd.DataFrame, name: str) -> List[dict]:
    required = ["code", "name", "kind", "rate", "rate_unit", "rate_text", "base_text", "citation", "state_share_of_increase",
                "source_url", "note"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: columns missing: {missing}")
    rows, seen = [], set()
    for number, row in enumerate(df.to_dict("records"), start=2):
        code, kind = _text(row["code"]), _text(row["kind"])
        if not code or code in seen:
            raise ValueError(f"{name}, line {number}: source code {code!r} is blank or listed twice")
        seen.add(code)
        if kind not in KINDS:
            raise ValueError(f"{name}, line {number}: {code}'s kind {kind!r} isn't one of {KINDS}")
        rate, unit = _amount(row["rate"]), _text(row["rate_unit"])
        if kind == "rate" and (rate is None or unit not in RATE_UNITS):
            raise ValueError(f"{name}, line {number}: {code} is raised by a rate, so it needs a rate and one of {RATE_UNITS}")
        share = _amount(row["state_share_of_increase"])
        if share is not None and not 0 < share <= 100:
            raise ValueError(f"{name}, line {number}: {code}'s state share of an increase must be a percent above 0")
        rows.append({"code": code, "name": _text(row["name"]), "kind": kind, "rate": rate, "rate_unit": unit,
                     "state_share_of_increase": share,
                     **{k: _text(row[k]) for k in ("rate_text", "base_text", "citation", "source_url", "note")},
                     "display_order": number - 1})
    return rows


def parse_revenue(df: pd.DataFrame, name: str, codes: set) -> List[dict]:
    required = ["code", "fiscal_year", "status", "general_fund", "education_trust_fund", "total", "rate_base_total",
                "source_url", "note"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: columns missing: {missing}")
    rows, seen = [], set()
    for number, row in enumerate(df.to_dict("records"), start=2):
        code, year, status = _text(row["code"]), int(row["fiscal_year"]), _text(row["status"])
        if code not in codes:
            raise ValueError(f"{name}, line {number}: source {code!r} isn't in the sources file")
        if (code, year) in seen:
            raise ValueError(f"{name}, line {number}: {code} {year} is listed twice")
        seen.add((code, year))
        if status not in STATUSES:
            raise ValueError(f"{name}, line {number}: status {status!r} isn't one of {STATUSES}")
        general, trust, total = _amount(row["general_fund"]), _amount(row["education_trust_fund"]), _amount(row["total"])
        if total is None:
            raise ValueError(f"{name}, line {number}: {code} {year} has no total")
        if general is not None and trust is not None and abs(general + trust - total) > TOLERANCE:
            raise ValueError(f"{name}, line {number}: {code} {year}'s funds ({general:,.0f} + {trust:,.0f}) don't add up to its total {total:,.0f}")
        base = _amount(row["rate_base_total"])
        if base is not None and base < total:
            raise ValueError(f"{name}, line {number}: {code} {year}'s rate raised {base:,.0f}, less than the state's {total:,.0f}")
        rows.append({"code": code, "fiscal_year": year, "status": status, "general_fund": general,
                     "education_trust_fund": trust, "total": total, "rate_base_total": base,
                     "source_url": _text(row["source_url"]),
                     "note": _text(row["note"])})
    return rows


def check_totals(revenue: List[dict], expected: dict) -> None:
    """Each configured year's rows against the report's own total"""
    for year, report in expected.items():
        rows = [r for r in revenue if r["fiscal_year"] == int(year)]
        if not rows:
            raise ValueError(f"State revenue {year}: no rows, but the config gives the report's total")
        total = sum(r["total"] for r in rows)
        if abs(total - report["total"]) > report.get("tolerance", TOLERANCE):
            raise ValueError(f"State revenue {year}: the rows add up to {total:,.0f}, the report says {report['total']:,.0f}")


def read(config: dict) -> tuple:
    directory = config["directory"]
    sources = parse_sources(pd.read_csv(config_path(f"{directory}/{config['sources_file']}")), config["sources_file"])
    revenue = parse_revenue(pd.read_csv(config_path(f"{directory}/{config['revenue_file']}")), config["revenue_file"],
                            {s["code"] for s in sources})
    check_totals(revenue, config.get("expected_totals", {}))
    return sources, revenue


def load(conn: Connection, years: Optional[Iterable[int]] = None) -> dict:
    """Load every source and, by default, every fiscal year in the revenue file."""
    config = load_config(CONFIG)
    sources, revenue = read(config)
    if years is not None:
        wanted = set(years)
        revenue = [r for r in revenue if r["fiscal_year"] in wanted]
    source_columns = ("code", "name", "kind", "rate", "rate_unit", "rate_text", "base_text", "citation",
                      "state_share_of_increase", "source_url", "note", "display_order")
    counts = {"state_revenue_source": upsert_rows(conn, "state_revenue_source", source_columns, ("code",),
                                                  [tuple(s[k] for k in source_columns) for s in sources])}
    ids = {code: id_ for id_, code in conn.exec_driver_sql("SELECT id, code FROM state_revenue_source").fetchall()}
    counts["state_revenue"] = upsert_rows(conn, "state_revenue", (
        "state_revenue_source_id_fk", "fiscal_year", "status", "general_fund", "education_trust_fund", "total",
        "rate_base_total", "source_url", "note"),
        ("state_revenue_source_id_fk", "fiscal_year"),
        [(ids[r["code"]], r["fiscal_year"], r["status"], r["general_fund"], r["education_trust_fund"], r["total"],
          r["rate_base_total"], r["source_url"], r["note"]) for r in revenue])
    for year in sorted({r["fiscal_year"] for r in revenue}):
        rows = [r for r in revenue if r["fiscal_year"] == year]
        logger.info(f"State revenue FY{year}: {len(rows)} sources, ${sum(r['total'] for r in rows) / 1e6:,.1f} million")
    return counts
