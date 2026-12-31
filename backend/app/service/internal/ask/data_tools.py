"""
The data tools Claude uses to answer a visitor's question.

Each tool reads the same services the site's pages use, so an answer's figures match the pages.
Data comes back as small datasets: a title, a unit, a header row and value rows, plus the site
page that shows the same data. The answer's charts and tables are built from these datasets on
the server (Claude only names which dataset to show), so their numbers always come from the
database.
"""
import math
from collections import defaultdict
from datetime import date
from functools import lru_cache
from statistics import median, quantiles
from typing import Callable, Dict, List, Optional
from urllib.parse import urlparse

from fastapi import HTTPException
from sqlalchemy import text
from sqlmodel import Session, select

from app.etl.core import load_config
from app.model.reference import DistrictService, OutsideSchool
from app.service.inflation import in_dollars_of
from app.service.public.acs_service import acs_service
from app.service.public.adequacy_aid_service import adequacy_aid_service
from app.service.public.assessment_service import assessment_service
from app.service.public.child_care_service import child_care_service
from app.service.public.class_size_service import class_size_service
from app.service.public.education_freedom_account_service import education_freedom_account_service
from app.service.public.enrollment_service import enrollment_service
from app.service.public.finance_service import finance_service
from app.service.public.location_service import location_service
from app.service.public.measurement_service import measurement_service
from app.service.public.outcome_service import outcome_service
from app.service.public.property_tax_service import property_tax_service
from app.service.public.question_two_service import question_two_service
from app.service.public.safety_service import safety_service
from app.service.public.special_education_aid_service import special_education_aid_service
from app.service.public.staff_service import staff_service

TOPICS = ["enrollment", "test_scores", "graduation", "spending", "balance_sheet", "staff", "safety", "efa", "question_two", "child_care", "census", "adequacy_aid", "special_education_aid", "property_tax"]
LEVELS = ["state", "district", "school"]

# Topics each level has, with the site page that shows them. Question 2, child care, the Census, adequacy
# aid and special education aid have no page yet, so their datasets name their source instead.
STATE_PAGES = {
    "enrollment": "/state/enrollment",
    "test_scores": "/state/academic",
    "graduation": "/state/outcomes",
    "spending": "/state/financials",
    "staff": "/state/staff",
    "safety": "/state/safety",
    "efa": "/state/efa",
}
DISTRICT_SECTIONS = {
    "enrollment": "enrollment",
    "test_scores": "academic",
    "graduation": "outcomes",
    "spending": "financials",
    "balance_sheet": "financials/balance-sheet",
    "staff": "staff",
    "safety": "safety",
    "efa": "efa",
}
SCHOOL_SECTIONS = {
    "enrollment": "enrollment",
    "test_scores": "academic",
    "graduation": "outcomes",
    "safety": "safety",
}

SUBJECTS = {1: "Math", 2: "Reading", 3: "Science"}
ALL_STUDENTS = 1

# Plain names for the state's student group and plan labels, as the site shows them
STUDENT_GROUPS = {
    "All students": "All Students",
    "IEP/SWD": "Students with Disabilities (IEP)",
    "Not IEP/SWD": "Students Without an IEP",
    "SES": "Low-Income (Free or Reduced-Price Meals)",
    "Not SES": "Not Low-Income",
    "EL - Current": "English Learners",
    "EL - Curr + Monitor Yr1-4": "English Learners, Current and Recently Exited",
    "Am. Indian": "American Indian or Alaska Native",
    "Asian+PI+Hawaiian": "Asian or Pacific Islander",
    "Black": "Black",
    "Hispanic": "Hispanic",
    "Two or More races": "Two or More Races",
    "White": "White",
    "Female": "Female",
    "Male": "Male",
    "Foster": "In Foster Care",
    "Homeless": "Experiencing Homelessness",
    "Migrant": "Migrant Families",
    "Military": "Military-Connected Families",
}
PLANS = {
    "4 Year College": "Four-Year College",
    "Less 4 Year College": "Two-Year College or Shorter Program",
    "Employed": "Working",
    "Armed Forces": "Military",
    "Unemployed": "Not Working",
    "Unknown": "Unknown",
    "Addl. High School": "Postgraduate Year at a High School",
}
EFA_STUDENTS_TYPE = 1  # "Base Aid": every EFA student gets it, so its count is the number of students
EFA_LOW_INCOME_TYPE = 2  # "Federal Free & Reduced (F&R) Price Meal Eligible"
EFA_SPECIAL_EDUCATION_TYPE = 3  # "Special Education Aid"
# EFA aid types as the statewide EFA page names them
EFA_AID = {
    "Base Aid": "Base amount (every EFA student)",
    "Federal Free & Reduced (F&R) Price Meal Eligible": "Extra: low-income (free or reduced-price meals)",
    "Special Education Aid": "Extra: special education",
    "English Language Learn Aid": "Extra: English learner",
    "3rd Grade Reading Aid": "Extra: grade 3 reading",
}
# October 1 enrollment types that are public schools, as on the statewide Enrollment page
PUBLIC_ENROLLMENT_TYPES = {
    "Public District Schools": "District schools",
    "Public Academies and Joint Maintenance Agreement Schools": "Academies",
    "Public Charter Schools": "Charter schools",
    "Interstate Schools": "Interstate schools",
}
PRIVATE_ENROLLMENT_TYPE = "Nonpublic Schools"
GRADE_YEARS = 11  # students by grade covers the latest year and the ten before it
# NH DOE's school profile measure for the share of students with disabilities (with an IEP)
DISABILITY_MEASURE = "Students with Disability (%)"

# Serious incidents from the School Safety Data Collection, as the Safety pages name them
INCIDENTS = {
    "Aggravated Felonious Sexual Assaults": "Aggravated sexual assault",
    "Arsons": "Arson",
    "Firearms Incidents Including More Than One Type of Weapon or Firearm": "Firearms: more than one type",
    "Firearms Possessions or Sales": "Firearm possession or sale",
    "First Degree Assaults": "First-degree assault",
    "Handgun Incidents": "Firearms: handgun",
    "Homicides": "Homicide",
    "Other Firearms Incidents": "Firearms: other",
    "Rifles/ Shotguns Incidents": "Firearms: rifle or shotgun",
    "Robberies": "Robbery",
}
DEGREES = {"Bachelor": "Bachelor's", "Masters": "Master's", "Beyond Masters": "Beyond master's", "None": "No degree reported"}
# Years whose degree counts add up to far more teachers than the staffing report can't be compared
# with (2011-12 statewide), so they're left out, as on the Staff page
MAX_DEGREE_COUNT_RATIO = 1.25


# Revenue sources as the site groups them, by the DOE-25 entry type's super category
REVENUE_SOURCES = ["Local", "State", "Federal", "Borrowing and transfers"]
# The state Financials page's spending lines and the group each is in (SPENDING_LINES in the
# frontend's stateMetrics.ts). Bond principal and transfers between funds are left out, as NH DOE's
# statewide total leaves them out.
SPENDING_LINES = {
    "Regular Instruction": "Instruction",
    "Vocational Education": "Instruction",
    "Other Instruction": "Instruction",
    "Special Education": "Special education",
    "Building Operations and Maintenance": "Support services",
    "Student Support": "Support services",
    "School Administration": "Support services",
    "Transportation": "Support services",
    "District Administration": "Support services",
    "Instructional Staff Support": "Support services",
    "Central Services": "Support services",
    "Business Services": "Support services",
    "Other Support Services": "Support services",
    "Debt Interest": "Everything else",
    "Food Service": "Everything else",
    "Construction and Facilities": "Everything else",
    "Other Programs": "Everything else",
}
SPENDING_GROUPS = ["Instruction", "Special education", "Support services", "Everything else"]
INSTRUCTION_LINES = {"Regular Programs": "Regular Instruction", "Special Programs": "Special Education", "Vocational Programs": "Vocational Education"}
SUPPORT_LINES = {
    "Operation/Maintenance of Plant": "Building Operations and Maintenance",
    "Student": "Student Support",
    "School Administration": "School Administration",
    "Student Transportation": "Transportation",
    "General Administration": "District Administration",
    "Instructional Staff": "Instructional Staff Support",
    "Central": "Central Services",
    "Business": "Business Services",
}
LINE_YEARS = 11  # spending by line covers the latest year and the ten before it
# The balance sheet's parts, by the DOE-25 entry type's super category
BALANCE_SECTIONS = {"Assets": "Assets", "Liabilities": "Liabilities", "Fund Equity": "Fund balance"}
UNASSIGNED = "Unassigned Fund Balance"
UNASSIGNED_RETAINED = "Unassigned Fund Balance Retained"


class DataToolError(Exception):
    """A tool input Claude can correct, such as an unknown place; sent back as an error tool result."""


def school_year(year: int) -> str:
    """2025 -> "2024-25", the site's school-year format."""
    return f"{year - 1}-{str(year)[-2:]}"


def _round(value: Optional[float], digits: int = 1) -> Optional[float]:
    return None if value is None else round(float(value), digits)


def _field(row, name):
    """A field from a service row, which is a dict or a response model."""
    return row.get(name) if isinstance(row, dict) else getattr(row, name, None)


def _grade_span(school) -> Optional[str]:
    """A school's grades as "Kindergarten to Grade 5", or None when it lists none."""
    grades = [g.name for g in sorted(school.grades or [], key=lambda g: g.id)]
    return f"{grades[0]} to {grades[-1]}" if grades else None


def _grade_order(name: str) -> int:
    """Sorts grade names by number ("Grade 3" before "Grade 10")."""
    return int("".join(c for c in name if c.isdigit()) or 0)


def dataset(title: str, unit: str, columns: List[str], rows: List[list], page: str, note: Optional[str] = None,
            column_units: Optional[Dict[str, str]] = None, key: Optional[str] = None, state_test: bool = False) -> dict:
    """One dataset as the tools return it. `unit` (percent, dollars, count, number, or rate: dollars per $1,000 of
    property value, to the cent) applies to every
    value column except those named in `column_units`, such as a count beside percentages. `key`
    names the dataset for compare_places. `state_test` marks the state test's results by year, which a chart
    of them shows with the years the test changed and the year with no test."""
    units = {name: (column_units or {}).get(name, unit) for name in columns[1:]}
    found = {"title": title, "unit": unit, "columns": columns, "units": units, "rows": rows, "page": page, "note": note, "key": key}
    return {**found, "state_test": True} if state_test else found


def _per_thousand(count: Optional[float], students: Optional[float]) -> Optional[float]:
    return _round(1000 * count / students) if count is not None and students else None


def _share(part: Optional[float], whole: Optional[float]) -> Optional[float]:
    return _round(100 * part / whole) if part is not None and whole else None


def _once(session: Session, name: str, load: Callable[[], object]):
    """A lookup loaded once per request (entry types, say), however many places a request covers."""
    if name not in session.info:
        session.info[name] = load()
    return session.info[name]


# -------------------- Places --------------------

# How a charter school is described to the model: it has no district to fall back on
CHARTER_SCHOOL = "public charter school, run by its own board rather than a school district"
# Topics a charter school has from its board's own annual financial report (DOE-25)
CHARTER_TOPICS = ("spending", "balance_sheet")
CHARTER_NOTE = "From the charter school board's own annual financial report (DOE-25), which covers every school under its charter. "
CHARTER_SOURCE = {"label": "NH Department of Education, DOE-25 annual financial reports",
                  "url": "https://my.doe.nh.gov/iPlatform/DOE25/DOE25Reports", "site": "my.doe.nh.gov"}

def find_places(session: Session, query: str) -> List[dict]:
    """
    Public districts, schools (public charter schools too) and towns whose name contains the query,
    best matches first. A district comes with where its students go for grades it doesn't run and
    whose students it takes; a charter school belongs to no district, so it comes without one. A private
    school or charter school board whose name has every word and that the reference library has facts
    about comes after them (_reference_places). When no place's name has every word, a name the library's
    facts give (a career center, a program) comes first, with the districts whose facts name it
    (_named_in_research).
    """
    words = [word for word in query.lower().replace(",", " ").split() if word not in {"school", "schools", "district", "nh", "the", "of"}]
    if not words:
        raise DataToolError("Give part of a district, school or town name to search for.")

    def matches(name: str) -> int:
        lowered = name.lower()
        return sum(1 for word in words if word in lowered)

    districts = list(location_service.get_districts(session, is_public=True))
    names = {d.id: d.name for d in districts}
    results = []
    for district in districts:
        score = matches(district.name)
        if score:
            results.append((score, 0, _district_place(session, district.id, district.name)))
    for town in location_service.get_towns(session):
        score = matches(town.name)
        district_ids = [i for i in (town.district_ids or []) if i in names]
        if score and district_ids:
            results.append((score, 1, {
                "kind": "town",
                "name": town.name,
                "districts": [{"id": i, "name": names[i], "page": f"/district/{i}"} for i in district_ids],
            }))
    for school in location_service.get_schools(session):
        # A school matches on its name or its town, so "Hampton schools" finds Marston School
        score = max(matches(school.name), matches(school.city or ""))
        if score and (_field(school, "district_id_fk") in names or school.kind == "charter"):
            results.append((score, 2, _school_place(school)))
    others = _reference_places(session)
    for ident, (name, kind, topics) in others.items():
        if matches(name) == len(words):
            results.append((len(words), 3, _reference_place(ident, name, kind, topics)))
    results.sort(key=lambda item: (-item[0], item[1], item[2]["name"]))
    found = [item[2] for item in results[:20]]
    if not results or results[0][0] < len(words):
        named = _named_in_research(session, query, names, others)
        if named:
            found.insert(0, named)
    return found


# How find_places describes a place that isn't a public district, by its district row's kind
REFERENCE_PLACE_TYPES = {
    "charter": "the board of a public charter school, which runs the school instead of a school district",
    "private": "a private school or organization",
}


def _reference_places(session: Session) -> Dict[int, tuple]:
    """
    The district rows that aren't public school districts (charter school boards, private schools, the
    Diocese of Manchester) but that the reference library has facts about, by id, with the topics that
    hold their facts, most facts first: {740: ("Next Charter School", "charter", ["district-transportation"])},
    loaded once a request. look_up_reference takes their ids, so their facts on local topics reach the Ask.
    """
    def load():
        rows = session.execute(text("""
            SELECT d.id, d.name, d.kind, t.slug, count(*) AS facts
            FROM district d JOIN reference_fact f ON f.district_id_fk = d.id JOIN reference_topic t ON t.id = f.reference_topic_id_fk
            WHERE NOT d.is_public AND f.review_by >= CURRENT_DATE
            GROUP BY d.id, d.name, d.kind, t.slug ORDER BY d.id, facts DESC, t.slug""")).all()
        found: Dict[int, tuple] = {}
        for row in rows:
            found.setdefault(row.id, (row.name, row.kind, []))[2].append(row.slug)
        return found

    return _once(session, "reference_places", load)


def _reference_place(ident: int, name: str, kind: str, topics: List[str]) -> dict:
    """A charter school board or private school as find_places gives it: no page and no data, only facts,
    and the topics that hold them"""
    return {
        "kind": "reference_place",
        "id": ident,
        "name": name,
        "type": REFERENCE_PLACE_TYPES.get(kind, kind),
        "topics": topics[:MAX_REFERENCE_TOPICS],
        "note": ("Not a public school district: the site has no data or page for it, but the reference library has facts about it, "
                 "under these topics. Call look_up_reference with this id as district_id and the topics that fit the question."),
    }


MAX_REFERENCE_TOPICS = 8


# The districts whose questions get each matching fact (reference_tools.related_places): a district's
# own facts, its towns', its SAU's and those of the outside schools its students attend. Facts past
# their review date aren't given, so they aren't counted.
RESEARCH_DISTRICTS = """
    WITH f AS (SELECT * FROM reference_fact WHERE search @@ {match} AND review_by >= CURRENT_DATE)
    SELECT district_id, count(*) AS facts FROM (
        SELECT f.district_id_fk AS district_id FROM f WHERE f.district_id_fk IS NOT NULL
        UNION ALL
        SELECT x.district_id_fk FROM f JOIN town_district_xref x ON x.town_id_fk = f.town_id_fk
        UNION ALL
        SELECT d.id FROM f JOIN district d ON d.sau_id_fk = f.sau_id_fk
        UNION ALL
        SELECT s.district_id_fk FROM f JOIN district_service s ON s.outside_school_id_fk = f.outside_school_id_fk
    ) found GROUP BY district_id ORDER BY facts DESC, district_id"""
MAX_RESEARCH_DISTRICTS = 5


def _named_in_research(session: Session, query: str, names: Dict[int, str], others: Dict[int, tuple]) -> Optional[dict]:
    """
    A name the site's data doesn't have as a district, school or town but the reference library's facts
    give, such as the Seacoast School of Technology (Exeter Region Cooperative) or Project DRIVE
    (Milford), with the districts whose facts name it, most facts first: the phrase, or failing that
    every word. Public districts come with their page; charter school boards and private schools
    (others, from _reference_places) with what they are. None when no fact names it.
    """
    for match in ("phraseto_tsquery('english', :q)", "plainto_tsquery('english', :q)"):
        counts = session.execute(text(RESEARCH_DISTRICTS.format(match=match)), {"q": query}).all()
        districts = []
        for row in counts:
            if row.district_id in names:
                districts.append({"id": row.district_id, "name": names[row.district_id], "page": f"/district/{row.district_id}", "facts": row.facts})
            elif row.district_id in others:
                name, kind, _topics = others[row.district_id]
                districts.append({"id": row.district_id, "name": name, "type": REFERENCE_PLACE_TYPES.get(kind, kind), "facts": row.facts})
        if districts:
            return {
                "kind": "named_in_research",
                "name": query.strip(),
                "note": ("No district, school or town in the site's data has this whole name, but facts in the reference library give it. "
                         "Call look_up_reference with a district's id (the first has the most facts naming it) and a query of the name; "
                         "say which place the facts are about."),
                "districts": districts[:MAX_RESEARCH_DISTRICTS],
            }
    return None


def _district_place(session: Session, district_id: int, name: str) -> dict:
    """A public district as find_places gives it, with where its students go for grades it doesn't run
    and the districts whose students it takes (_arrangements)"""
    found = {"kind": "district", "id": district_id, "name": name, "page": f"/district/{district_id}"}
    for key, items in _arrangements(session).get(district_id, {}).items():
        if items:
            found[key] = items
    return found


# How find_places names each kind of district_service arrangement
ARRANGEMENT_NAMES = {
    "tuition_contract": "tuition contract",
    "area_agreement": "AREA agreement",
    "cooperative": "cooperative district",
    "choice": "families' choice, tuition paid by the district",
    "no_contract": "tuition paid without a written contract",
    "interstate_district": "interstate school district",
    "joint_maintenance": "joint maintenance agreement",
}


def _grade_range(low: int, high: int) -> str:
    """Grades as "grades 9 to 12" or "kindergarten to grade 6" (0 is kindergarten)"""
    if low == high:
        return "kindergarten" if low == 0 else f"grade {low}"
    return f"kindergarten to grade {high}" if low == 0 else f"grades {low} to {high}"


def _school_year(day: date) -> str:
    """The school year a date falls in, July to June: 2027-07-01 is in 2027-28"""
    year = day.year if day.month >= 7 else day.year - 1
    return f"{year}-{(year + 1) % 100:02d}"


def _arrangements(session: Session) -> Dict[int, Dict[str, List[dict]]]:
    """
    Where each public district's students go for grades it doesn't run (district_service), and the
    districts whose students it takes, by district id: {"students_attend": [...], "takes_students_from":
    [...]}, loaded once a request. Arrangements that have ended are left out, and one that hasn't
    started is marked upcoming. Each has an id to cite ("a" and its row's id) and, under "_source", the
    page it came from, which the Ask keeps for the answer's sources rather than show Claude.
    """
    def load():
        today = date.today()
        names = {d.id: d.name for d in location_service.get_districts(session, is_public=True)}
        rows = session.exec(
            select(DistrictService, OutsideSchool)
            .outerjoin(OutsideSchool, OutsideSchool.id == DistrictService.outside_school_id_fk)
            .where(DistrictService.ends.is_(None) | (DistrictService.ends >= today))
        ).all()
        found: Dict[int, Dict[str, List[dict]]] = defaultdict(lambda: {"students_attend": [], "takes_students_from": []})
        # Lowest grades first, then by the school or district's name, the current arrangement before the next
        rows = sorted(rows, key=lambda pair: (pair[0].grade_low, pair[0].grade_high,
                                              pair[1].name if pair[1] else names.get(pair[0].receiving_district_id_fk, ""),
                                              pair[0].starts or date.min))
        for row, outside in rows:
            receiving = row.receiving_district_id_fk
            if row.district_id_fk not in names or (outside is None and receiving not in names):
                continue
            sender = names[row.district_id_fk]
            terms = {"id": f"a{row.id}", "grades": _grade_range(row.grade_low, row.grade_high),
                     "arrangement": ARRANGEMENT_NAMES.get(row.arrangement, row.arrangement)}
            if row.starts:
                terms["first_year"] = _school_year(row.starts)
            if row.ends:
                terms["last_year"] = _school_year(row.ends)
            if row.starts and row.starts > today:
                terms["upcoming"] = True
            if outside is not None:
                where = {"name": outside.name, "type": f"{outside.kind.replace('_', ' ')} in {outside.state}"}
            else:
                where = {"name": names[receiving], "district_id": receiving, "page": f"/district/{receiving}"}
            source = {"label": f"{sender} students attending {where['name']}", "url": row.source_url}
            found[row.district_id_fk]["students_attend"].append(
                {**where, **terms, **({"note": row.note} if row.note else {}), "_source": source})
            if outside is None:
                found[receiving]["takes_students_from"].append(
                    {"name": sender, "district_id": row.district_id_fk, "page": f"/district/{row.district_id_fk}", **terms, "_source": source})
        for lists in found.values():
            lists["takes_students_from"].sort(key=lambda item: item["name"])
        return dict(found)

    return _once(session, "district_service", load)


def _school_place(school) -> dict:
    """A public or charter school as find_places gives it"""
    found = {
        "kind": "school",
        "id": school.id,
        "name": school.name,
        "town": (school.city or "").title(),
        "grades": _grade_span(school),
        "page": f"/school/{school.id}",
    }
    if school.kind == "charter":
        found["type"] = CHARTER_SCHOOL
    else:
        found["district_id"] = _field(school, "district_id_fk")
    if school.not_yet_reported:
        found["opened"] = school.open_date.isoformat()
        found["no_figures_yet"] = school.not_yet_reported
    return found


def page_place(session: Session, kind: str, place_id: int) -> dict:
    """
    The district or school whose page on the site a question was asked from, as find_places gives
    it; a school in a district comes with its district's name, so its page can be linked too. Only
    the places find_places finds: public districts, and their current schools and charter schools.
    """
    districts = {d.id: d.name for d in location_service.get_districts(session, is_public=True)}
    if kind == "district":
        if place_id not in districts:
            raise DataToolError(f"No public school district has id {place_id}.")
        return _district_place(session, place_id, districts[place_id])
    school = next((s for s in location_service.get_schools(session) if s.id == place_id), None)
    if school is None or not (_field(school, "district_id_fk") in districts or school.kind == "charter"):
        raise DataToolError(f"No current public school has id {place_id}.")
    found = _school_place(school)
    if "district_id" in found:
        found["district"] = districts[found["district_id"]]
    return found


def list_schools(session: Session, district_id: int) -> List[dict]:
    """A public district's current schools, with their grades and pages."""
    place = _place(session, "district", district_id)
    schools = []
    for school in location_service.get_schools(session, district_id=place["id"]):
        schools.append({
            "id": school.id,
            "name": school.name,
            "town": (school.city or "").title(),
            "grades": _grade_span(school),
            "page": f"/school/{school.id}",
        })
    return sorted(schools, key=lambda school: school["name"])


def _place(session: Session, level: str, place_id: Optional[int]) -> dict:
    """The place a data request is about, checked: a public district or a current school (with its district's kind)."""
    if level == "state":
        return {"level": "state", "id": None, "name": "New Hampshire (statewide)"}
    if place_id is None:
        raise DataToolError(f"A {level} id is required; use find_places to look it up.")
    if level == "district":
        districts = {d.id: d for d in location_service.get_districts(session, is_public=True)}
        if place_id not in districts:
            raise DataToolError(f"No public school district has id {place_id}; use find_places to look it up.")
        return {"level": "district", "id": place_id, "name": districts[place_id].name}
    schools = {s.id: s for s in location_service.get_schools(session)}
    if place_id not in schools:
        raise DataToolError(f"No current school has id {place_id}; use find_places to look it up.")
    school = schools[place_id]
    return {"level": "school", "id": place_id, "name": school.name, "district_id": _field(school, "district_id_fk"),
            "kind": school.kind, "opened": school.open_date.isoformat() if school.open_date else None,
            "not_yet_reported": school.not_yet_reported}


def _charter_board(place: dict) -> dict:
    """A charter school as the board that files its financial report: the topics in CHARTER_TOPICS take it as a district"""
    return {**place, "level": "charter", "id": place["district_id"]}


def _with_charter_source(place: dict, datasets: List[dict]) -> List[dict]:
    """A charter school's finances aren't on a page of the site: their source is the state's own reports"""
    if place["level"] == "charter":
        for item in datasets:
            item["note"] = CHARTER_NOTE + (item.get("note") or "")
            item["source"] = CHARTER_SOURCE
    return datasets


def page_for(place: dict, topic: str) -> Optional[str]:
    """The site page showing a topic for a place, or None when no page shows it."""
    if place["level"] == "state":
        return STATE_PAGES.get(topic)
    if place["level"] == "charter":
        return None
    section = (DISTRICT_SECTIONS if place["level"] == "district" else SCHOOL_SECTIONS).get(topic)
    return f"/{place['level']}/{place['id']}/{section}" if section else None


# -------------------- Topics --------------------

def _enrollment(session: Session, place: dict) -> List[dict]:
    page = page_for(place, "enrollment")
    by_grade: Dict[int, Dict[tuple, float]] = defaultdict(lambda: defaultdict(float))  # year -> (grade id, name) -> students
    if place["level"] == "state":
        by_year: Dict[int, dict] = defaultdict(lambda: defaultdict(int))
        private: Dict[int, int] = defaultdict(int)
        for row in enrollment_service.get_state_enrollment_by_type(session):
            kind = PUBLIC_ENROLLMENT_TYPES.get(row["enrollment_type"]["name"])
            if kind:
                by_year[row["year"]][kind] += row["enrollment"] or 0
                if row.get("grade"):
                    by_grade[row["year"]][(row["grade"]["id"], row["grade"]["name"])] += row["enrollment"] or 0
            elif row["enrollment_type"]["name"] == PRIVATE_ENROLLMENT_TYPE:
                private[row["year"]] += row["enrollment"] or 0
        kinds = list(PUBLIC_ENROLLMENT_TYPES.values())
        public = {year: sum(by_year[year].values()) for year in by_year}
        private_rows = [[school_year(year), public[year], private[year], _share(private[year], public[year] + private[year])]
                        for year in sorted(private) if year in public]
        return [*([dataset(
            "Public and private school students (October 1), statewide", "count",
            ["School year", "Public schools", "Private schools", "Share in private schools"], private_rows, page,
            "Private school counts are statewide only and come out a year after public ones. Education Freedom Account students aren't counted. There are no homeschool counts.",
            {"Share in private schools": "percent"},
        )] if private_rows else []), dataset(
            "Public school students (October 1), statewide", "count",
            ["School year", "All public schools", *kinds],
            [[school_year(year), sum(by_year[year].values()), *(by_year[year].get(kind, 0) for kind in kinds)] for year in sorted(by_year)],
            page,
            "Every public school student, preschool to grade 12, counted on October 1, as on the statewide Enrollment page.",
            key="students",
        ), *_student_needs(session, place),
            *_grades(by_grade, place, page, "Every public school student, counted on October 1, as in the statewide Enrollment page's grade table."),
            *_disabilities(session, place)]
    if place["level"] == "district":
        totals: Dict[int, float] = defaultdict(float)
        for row in enrollment_service.get_town_enrollments(session, district_id=place["id"]):
            totals[_field(row, "year")] += _field(row, "enrollment") or 0
            grade = _field(row, "grade")
            if grade:
                by_grade[_field(row, "year")][(_field(grade, "id"), _field(grade, "name"))] += _field(row, "enrollment") or 0
        return [dataset(
            f"Public school students living in the {place['name']} district's towns", "count",
            ["School year", "Students"],
            [[school_year(year), round(totals[year])] for year in sorted(totals)],
            page,
            "Students who live in the district's towns, wherever they attend public school, as on the district's Enrollment page.",
            key="students",
        ), *_student_needs(session, place),
            *_grades(by_grade, place, page, "Students who live in the district's towns, wherever they attend public school, counted on October 1."),
            *_disabilities(session, place)]
    totals = defaultdict(float)
    for row in enrollment_service.get_school_enrollments(session, school_id=place["id"]):
        totals[_field(row, "year")] += _field(row, "enrollment") or 0
        grade = _field(row, "grade")
        if grade:
            by_grade[_field(row, "year")][(_field(grade, "id"), _field(grade, "name"))] += _field(row, "enrollment") or 0
    return [dataset(
        f"Students at {place['name']} (October 1)", "count",
        ["School year", "Students"],
        [[school_year(year), round(totals[year])] for year in sorted(totals)],
        page, key="students",
    ), *_student_needs(session, place),
        *_grades(by_grade, place, page, "Students at the school, counted on October 1."),
        *_disabilities(session, place)]


def _grades(by_grade: Dict[int, Dict[tuple, float]], place: dict, page: str, note: str) -> List[dict]:
    """Students by grade: each grade over the latest years, and the latest year against ten years before."""
    years = sorted(year for year in by_grade if any(by_grade[year].values()))[-GRADE_YEARS:]
    if not years:
        return []
    grades = sorted({grade for year in years for grade, students in by_grade[year].items() if students})
    names = [name for _, name in grades]
    latest, earlier = years[-1], years[0]

    def count(year: int, grade: tuple) -> Optional[int]:
        return round(by_grade[year][grade]) if grade in by_grade[year] else None
    rows = [[name, count(latest, grade), count(earlier, grade)] for grade, name in zip(grades, names)]
    rows.append(["All grades", sum(row[1] or 0 for row in rows), sum(row[2] or 0 for row in rows)])
    return [
        dataset(
            f"Students by grade and year, {place['name']}", "count", ["School year", *names],
            [[school_year(year), *(count(year, grade) for grade in grades)] for year in years], page, note, key="grades",
        ),
        dataset(
            f"Students by grade, {school_year(latest)}, {place['name']}", "count",
            ["Grade", "Students", f"Students in {school_year(earlier)}"], rows, page, note,
        ),
    ]


def _disabilities(session: Session, place: dict) -> List[dict]:
    """The share of students with disabilities (with an IEP) by year, from NH DOE's school profiles."""
    types = _once(session, "measurement_types", lambda: {t.name: t.id for t in measurement_service.get_measurement_types(session)})
    if DISABILITY_MEASURE not in types:
        return []
    type_id = types[DISABILITY_MEASURE]
    if place["level"] == "state":
        rows = measurement_service.get_state_measurements(session, measurement_type_id=type_id)
        page = STATE_PAGES["efa"]
        note = ("Students with an IEP (an individualized education program for a disability) as a share of all students. "
                "The data has no statewide count, so this is the districts' shares averaged, weighted by enrollment, as on the statewide EFA page.")
    else:
        rows = measurement_service.get_measurements(session, measurement_type_id=type_id, **{f"{place['level']}_id": place["id"]})
        page = page_for(place, "enrollment")
        note = "Students with an IEP (an individualized education program for a disability) as a share of the students enrolled, from NH DOE's school profiles."
    values = {_field(row, "year"): _field(row, "field") for row in rows if _field(row, "field") is not None}
    if not values:
        return []
    return [dataset(
        f"Students with disabilities, {place['name']}", "percent", ["School year", "Share of students"],
        [[school_year(year), _round(values[year])] for year in sorted(values)], page, note, key="disabilities",
    )]


def _student_needs(session: Session, place: dict) -> List[dict]:
    """English learners and low-income students (eligible for free or reduced-price meals), by year."""
    level, place_id = place["level"], place["id"]
    page = page_for(place, "enrollment")
    if level == "state":
        learners, meals = enrollment_service.get_state_english_learner(session), enrollment_service.get_state_reduced_lunch(session)
    elif level == "district":
        learners = enrollment_service.get_district_english_learner(session, district_id=place_id)
        meals = enrollment_service.get_district_reduced_lunch(session, district_id=place_id)
    else:
        learners, meals = [], enrollment_service.get_school_reduced_lunch(session, school_id=place_id)
    results = []
    learner_rows = [[school_year(r["year"]), r["eligible"], _round(100 * r["eligible"] / r["enrollment"]) if r["enrollment"] else None]
                    for r in sorted(learners, key=lambda r: r["year"]) if r.get("eligible") is not None]
    if learner_rows:
        results.append(dataset(
            f"English learners, {place['name']}", "count",
            ["School year", "English learners", "Share of students"], learner_rows, page,
            "Students eligible for English language services, as a count and a share of enrollment.",
            {"Share of students": "percent"}, key="english_learners",
        ))
    meal_rows = [[school_year(r["year"]), r["eligible"], _round(100 * r["eligible"] / r["enrollment"]) if r["enrollment"] else None]
                 for r in sorted(meals, key=lambda r: r["year"]) if r.get("eligible") is not None]
    if meal_rows:
        results.append(dataset(
            f"Low-income students (free or reduced-price meals), {place['name']}", "count",
            ["School year", "Low-income students", "Share of students"], meal_rows, page,
            "Students eligible for free or reduced-price school meals, the usual measure of low family income.",
            {"Share of students": "percent"}, key="low_income",
        ))
    return results


def _assessment_rows(session: Session, place: dict) -> list:
    if place["level"] == "state":
        return assessment_service.get_state_assessments(session)
    if place["level"] == "district":
        return assessment_service.get_district_assessments(session, district_id=place["id"])
    return assessment_service.get_school_assessments(session, school_id=place["id"])


def _proficiency(row) -> Optional[object]:
    """A share proficient, or "<10%" / ">90%" where the state reports only that."""
    value = _field(row, "above_proficient_percentage")
    if value is not None:
        return _round(value, 0)
    exception = _field(row, "above_proficient_percentage_exception")
    return {"SCORE_UNDER_10": "<10%", "SCORE_OVER_90": ">90%"}.get(exception)


def _test_scores(session: Session, place: dict) -> List[dict]:
    page = page_for(place, "test_scores")
    rows = _assessment_rows(session, place)
    subgroups = {g["id"]: STUDENT_GROUPS.get(g["name"], g["name"]) for g in assessment_service.get_assessment_subgroups(session)}
    grades = {g.id: g.name for g in location_service.get_grades(session)}
    by_year: Dict[int, dict] = defaultdict(dict)
    top: Dict[int, dict] = defaultdict(dict)
    for row in rows:
        if _field(row, "grade_id") is None and _field(row, "assessment_subgroup_id") == ALL_STUDENTS:
            subject = SUBJECTS.get(_field(row, "assessment_subject_id"))
            by_year[_field(row, "year")][subject] = _proficiency(row)
            if _field(row, "level_4_percentage") is not None:
                top[_field(row, "year")][subject] = _round(_field(row, "level_4_percentage"), 0)
    if not by_year:
        return []
    latest = max(by_year)
    results = [dataset(
        f"Percent proficient by year, all students, {place['name']}", "percent",
        ["School year", *SUBJECTS.values()],
        [[school_year(year), *(by_year[year].get(subject) for subject in SUBJECTS.values())] for year in sorted(by_year)],
        page,
        "Proficient means level 3 or 4 of 4. The state changed tests in 2014-15 and 2017-18, so scores before and after aren't directly comparable. No tests were given in spring 2020.",
        key="proficiency", state_test=True,
    )]
    if top:
        results.append(dataset(
            f"Percent at the highest level (4 of 4) by year, all students, {place['name']}", "percent",
            ["School year", *SUBJECTS.values()],
            [[school_year(year), *(top[year].get(subject) for subject in SUBJECTS.values())] for year in sorted(top)],
            page, "The share of students above the grade-level standard, the top of the four levels.", state_test=True,
        ))
    by_group: Dict[str, dict] = defaultdict(dict)
    by_grade: Dict[str, dict] = defaultdict(dict)
    for row in rows:
        if _field(row, "year") != latest:
            continue
        subject = SUBJECTS.get(_field(row, "assessment_subject_id"))
        if _field(row, "grade_id") is None:
            by_group[subgroups.get(_field(row, "assessment_subgroup_id"), "Unknown")][subject] = _proficiency(row)
        elif _field(row, "assessment_subgroup_id") == ALL_STUDENTS:
            by_grade[grades.get(_field(row, "grade_id"), str(_field(row, "grade_id")))][subject] = _proficiency(row)
    group_order = list(STUDENT_GROUPS.values())
    group_rows = [[name, *(by_group[name].get(s) for s in SUBJECTS.values())]
                  for name in sorted(by_group, key=lambda n: group_order.index(n) if n in group_order else 99)
                  if any(by_group[name].get(s) is not None for s in SUBJECTS.values())]
    if len(group_rows) > 1:
        results.append(dataset(
            f"Percent proficient by student group, {school_year(latest)}, {place['name']}", "percent",
            ["Student group", *SUBJECTS.values()], group_rows, page,
            "Groups with too few students to report are left out.",
        ))
    grade_rows = [[name, *(by_grade[name].get(s) for s in SUBJECTS.values())]
                  for name in sorted(by_grade, key=_grade_order)]
    if grade_rows:
        results.append(dataset(
            f"Percent proficient by grade, {school_year(latest)}, all students, {place['name']}", "percent",
            ["Grade", *SUBJECTS.values()], grade_rows, page,
        ))
    # Each grade over the years, one dataset per subject, for questions about a single grade
    for subject_id, subject in SUBJECTS.items():
        by_grade_year: Dict[int, dict] = defaultdict(dict)
        for row in rows:
            if _field(row, "assessment_subject_id") == subject_id and _field(row, "grade_id") is not None and _field(row, "assessment_subgroup_id") == ALL_STUDENTS:
                by_grade_year[_field(row, "year")][grades.get(_field(row, "grade_id"), str(_field(row, "grade_id")))] = _proficiency(row)
        names = sorted({name for values in by_grade_year.values() for name in values}, key=_grade_order)
        if names and len(by_grade_year) > 1:
            results.append(dataset(
                f"Percent proficient in {subject.lower()} by grade and year, all students, {place['name']}", "percent",
                ["School year", *names],
                [[school_year(year), *(by_grade_year[year].get(name) for name in names)] for year in sorted(by_grade_year)],
                page, state_test=True,
            ))
    return results


def _graduation(session: Session, place: dict) -> List[dict]:
    page = page_for(place, "graduation")
    level, place_id = place["level"], place["id"]
    if level == "state":
        cohorts = outcome_service.get_state_graduation_cohort(session)
        plans = outcome_service.get_state_post_graduation(session)
        exits = outcome_service.get_state_early_exit(session)
    elif level == "district":
        cohorts = outcome_service.get_district_graduation_cohort(session, district_id=place_id)
        plans = outcome_service.get_district_post_graduation(session, district_id=place_id)
        exits = outcome_service.get_district_early_exit(session, district_id=place_id)
    else:
        cohorts = outcome_service.get_school_graduation_cohort(session, school_id=place_id)
        plans = outcome_service.get_school_post_graduation(session, school_id=place_id)
        exits = outcome_service.get_school_early_exit(session, school_id=place_id)
    results = []
    cohort_rows = []
    for cohort in sorted(cohorts, key=lambda c: c["year"]):
        size = cohort["cohort_size"]
        if not size:
            continue
        other = size - cohort["graduate"] - cohort["earned_hiset"] - cohort["dropped_out"]
        cohort_rows.append([
            f"Class of {cohort['year']}",
            _round(100 * cohort["graduate"] / size), _round(100 * cohort["dropped_out"] / size),
            _round(100 * cohort["earned_hiset"] / size), _round(100 * other / size), size,
        ])
    if cohort_rows:
        results.append(dataset(
            f"Four-year graduation rate and outcomes by class, {place['name']}", "percent",
            ["Class", "Graduated", "Dropped out", "Earned a HiSET", "Still in high school or other", "Students in class"],
            cohort_rows, page,
            "Each class is the students who started grade 9 together, adjusted for transfers. Graduated means a regular or adult diploma within four years; HiSET is a high school equivalency test; still in high school or other includes students who left with a non-standard diploma.",
            {"Students in class": "count"}, key="cohorts",
        ))
    plan_counts: Dict[int, dict] = defaultdict(dict)
    for row in plans:
        plan_counts[row["year"]][PLANS.get(row["post_graduation_type"]["name"], row["post_graduation_type"]["name"])] = row["value"]
    if plan_counts:
        plan_names = [name for name in PLANS.values() if any(name in counts for counts in plan_counts.values())]
        plan_rows = []
        for year in sorted(plan_counts):
            total = sum(v or 0 for v in plan_counts[year].values())
            if total:
                plan_rows.append([f"Class of {year}", *(_round(100 * (plan_counts[year].get(name) or 0) / total) for name in plan_names), total])
        results.append(dataset(
            f"Graduates' plans after high school, {place['name']}", "percent",
            ["Class", *plan_names, "Graduates reported"], plan_rows, page,
            "Plans graduates report at the end of senior year, not confirmed enrollment or jobs. Shares of all graduates reported that year.",
            {"Graduates reported": "count"}, key="plans",
        ))
    exit_rows = [[school_year(row["year"]), _round(100 * row["annual_dropout_percentage"], 2)]
                 for row in sorted(exits, key=lambda r: r["year"]) if row.get("annual_dropout_percentage") is not None]
    if exit_rows:
        results.append(dataset(
            f"Annual dropout rate, grades 9-12, {place['name']}", "percent",
            ["School year", "Dropped out that year"], exit_rows, page,
            "Share of all high school students who dropped out during the school year; lower than the share of a class that drops out over four years.",
        ))
    return results


def _spending(session: Session, place: dict) -> List[dict]:
    if place["level"] == "school":
        raise DataToolError("Spending is reported for districts and the state, not individual schools; ask for the school's district.")
    page = page_for(place, "spending")
    if place["level"] == "state":
        rows = finance_service.get_state_per_pupil_costs(session)
    elif place["level"] == "charter":
        rows = []  # the state's cost per pupil leaves charter schools out
    else:
        rows = finance_service.get_district_per_pupil_costs(session, district_id=place["id"])
    rows = sorted(rows, key=lambda r: _field(r, "year"))
    results = []
    if rows:
        latest = _field(rows[-1], "year")
        adjusted = f"All grades in {school_year(latest)} dollars"
        results.append(dataset(
            f"Cost per student, {place['name']}", "dollars",
            ["School year", "All grades", "Elementary", "Middle", "High", adjusted],
            [[school_year(_field(r, "year")), _field(r, "total"), _field(r, "elementary"), _field(r, "middle"), _field(r, "high"),
              in_dollars_of(_field(r, "total"), _field(r, "year"), latest)] for r in rows],
            page,
            f"The state's cost per pupil: operating spending less tuition and transportation, per student. The last column adjusts all grades for inflation into {school_year(latest)} dollars (consumer price index), as the page's inflation switch does.",
            key="cost",
        ))
    return _with_charter_source(place, results + _money(session, place, page))


def _revenue_source(entry_type) -> str:
    category = getattr(entry_type, "category", None)
    name = category.super_category.name if category and category.super_category else ""
    return next((source for source in ("Local", "State", "Federal") if source in name), "Borrowing and transfers")


def _spending_line(entry_type) -> Optional[str]:
    """The spending line a DOE-25 expenditure entry type is part of, or None when it's left out."""
    category = getattr(entry_type, "category", None)
    category_name = category.name if category else None
    super_name = category.super_category.name if category and category.super_category else ""
    name = entry_type.name or ""
    if category_name == "Fund Transfers" or name in ("Transfer to Other Funds", "Principal"):
        return None
    if category_name == "Instruction":
        return INSTRUCTION_LINES.get(name, "Other Instruction")
    if category_name == "Support Services":
        return SUPPORT_LINES.get(name, "Other Support Services")
    if category_name == "Debt Service":
        return "Debt Interest"
    if "Food Service" in super_name:
        return "Food Service"
    if name == "Facilities Acquisition & Construction":
        return "Construction and Facilities"
    # Adult education, community service, programs for private schools, and payments to charter schools
    return "Other Programs"


def _money(session: Session, place: dict, page: str) -> List[dict]:
    """Revenue by source and spending by category from the DOE-25 reports, by year."""
    revenue_types = _once(session, "revenue_types", lambda: {t.id: _revenue_source(t) for t in finance_service.get_revenue_entry_types(session)})
    spending_types = _once(session, "spending_types", lambda: {t.id: _spending_line(t) for t in finance_service.get_expenditure_entry_types(session)})
    revenue: Dict[int, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    spending: Dict[int, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    if place["level"] == "state":
        for row in finance_service.get_state_revenue(session):
            revenue[row.year][revenue_types.get(row.revenue_entry_type_id_fk, "Borrowing and transfers")] += row.value or 0
        for row in finance_service.get_state_expenditure(session):
            line = spending_types.get(row.expenditure_entry_type_id_fk)
            if line:
                spending[row.year][line] += row.value or 0
    else:
        try:
            reports = finance_service.get_financial_report(session, district_id=place["id"])
        except HTTPException:
            reports = []
        for report in reports:
            year = report.doe_form.year
            for row in report.revenues or []:
                revenue[year][revenue_types.get(row.revenue_entry_type_id_fk, "Borrowing and transfers")] += row.value or 0
            for row in report.expenditures or []:
                line = spending_types.get(row.expenditure_entry_type_id_fk)
                if line:
                    spending[year][line] += row.value or 0
    results = []
    districts_only = "School districts only: public charter schools' own reports aren't in it. " if place["level"] == "state" else ""
    local_note = ("Local is mostly donations, tuition from school districts and fees: a charter school raises no property taxes."
                  if place["level"] == "charter" else "Local is mostly property taxes.")
    if revenue:
        share_columns = [f"{source} share" for source in REVENUE_SOURCES[:3]]
        rows = []
        for year in sorted(revenue):
            total = sum(revenue[year].values())
            rows.append([school_year(year), *(round(revenue[year][source]) for source in REVENUE_SOURCES), round(total),
                         *(_share(revenue[year][source], total) for source in REVENUE_SOURCES[:3])])
        results.append(dataset(
            f"Revenue by source, {place['name']}", "dollars",
            ["School year", *REVENUE_SOURCES, "Total revenue", *share_columns], rows, page,
            districts_only + "All revenue reported to the state on the DOE-25, every fund. " + local_note + " Borrowing and transfers are bond sales and transfers between funds. Not adjusted for inflation.",
            {column: "percent" for column in share_columns}, key="revenue",
        ))
    if spending:
        share_columns = [f"{group} share" for group in SPENDING_GROUPS]
        rows = []
        for year in sorted(spending):
            groups = {group: sum(v for line, v in spending[year].items() if SPENDING_LINES[line] == group) for group in SPENDING_GROUPS}
            total = sum(groups.values())
            rows.append([school_year(year), *(round(groups[group]) for group in SPENDING_GROUPS), round(total),
                         *(_share(groups[group], total) for group in SPENDING_GROUPS)])
        results.append(dataset(
            f"Spending by category, {place['name']}", "dollars",
            ["School year", *SPENDING_GROUPS, "Total spending", *share_columns], rows, page,
            districts_only + "All spending reported on the DOE-25 except bond principal and transfers between funds; this is total spending, not cost per student. Special education is the special programs instruction line. Not adjusted for inflation.",
            {column: "percent" for column in share_columns}, key="categories",
        ))
        years = sorted(spending)[-LINE_YEARS:]
        lines = [line for line in SPENDING_LINES if any(spending[year].get(line) for year in years)]
        results.append(dataset(
            f"Spending by line, {place['name']}", "dollars",
            ["School year", *lines],
            [[school_year(year), *(round(spending[year].get(line, 0)) for line in lines)] for year in years], page,
            districts_only + "Each spending line summed over school levels and funds, as in the spending tables on the site. Vocational education is career and technical education. Not adjusted for inflation.",
        ))
    return results


def _balance_sheet(session: Session, place: dict) -> List[dict]:
    """A district's DOE-25 balance sheet: fund balance by year, and every line in the latest two years."""
    if place["level"] not in ("district", "charter"):
        raise DataToolError("Balance sheets are reported for districts, not the state or individual schools; ask for a district.")
    page = page_for(place, "balance_sheet")
    types = _once(session, "balance_types", lambda: {t.id: t for t in finance_service.get_balance_entry_types(session)})
    try:
        reports = finance_service.get_financial_report(session, district_id=place["id"])
    except HTTPException:
        reports = []
    lines: Dict[int, Dict[tuple, float]] = defaultdict(lambda: defaultdict(float))  # year -> (section, category, line) -> dollars
    for report in reports:
        for row in report.balance_sheets or []:
            entry = types.get(row.balance_entry_type_id_fk)
            if entry is None or not row.value:
                continue
            category = entry.category
            section = BALANCE_SECTIONS.get(category.super_category.name if category and category.super_category else None, "Other")
            # The DOE-25 types file the unassigned fund balance under assigned
            part = "Unassigned" if entry.name == UNASSIGNED else category.name if category else ""
            lines[report.doe_form.year][(section, part, entry.name)] += row.value
    if not lines:
        return []
    years = sorted(lines)

    def total(year: int, section: str) -> int:
        return round(sum(value for (part, _, _), value in lines[year].items() if part == section))

    def line(year: int, name: str) -> int:
        return round(sum(value for (_, _, entry), value in lines[year].items() if entry == name))
    note = ("From the district's DOE-25 balance sheet at the end of the school year (June 30), all funds added together as on the "
            "site's Balance Sheet tab. Fund balance is what's left after liabilities, much of it set aside for a purpose; the unassigned "
            "fund balance is the part not set aside for anything. Assets and liabilities include what the district's funds owe each other "
            "(interfund), which can be large in some years. Not adjusted for inflation.")
    results = [dataset(
        f"Fund balance by year, {place['name']}", "dollars",
        ["School year", "Unassigned fund balance", "Unassigned fund balance retained", "Total fund balance", "Total assets", "Total liabilities"],
        [[school_year(year), line(year, UNASSIGNED), line(year, UNASSIGNED_RETAINED), total(year, "Fund balance"), total(year, "Assets"),
          total(year, "Liabilities")] for year in years],
        page, note + ' "Unassigned fund balance retained" is the DOE-25 line of that name, under committed fund balance.', key="fund_balance",
    )]
    latest, previous = years[-1], (years[-2] if len(years) > 1 else None)
    order = list(BALANCE_SECTIONS.values())
    keys = sorted(set(lines[latest]) | set(lines[previous] if previous else ()),
                  key=lambda key: (order.index(key[0]) if key[0] in order else len(order), key[1], key[2]))
    results.append(dataset(
        f"Balance sheet, end of {school_year(latest)}, {place['name']}", "dollars",
        ["Line", "Section", f"End of {school_year(latest)}", *([f"End of {school_year(previous)}"] if previous else [])],
        [[name, f"{section}: {category}" if category else section, round(lines[latest].get((section, category, name), 0)),
          *([round(lines[previous].get((section, category, name), 0))] if previous else [])] for section, category, name in keys],
        page, note,
    ))
    return _with_charter_source(place, results)


def _staff(session: Session, place: dict) -> List[dict]:
    if place["level"] == "school":
        raise DataToolError("Staff figures are reported for districts and the state, not individual schools; ask for the school's district.")
    page = page_for(place, "staff")
    if place["level"] == "state":
        salaries = staff_service.get_state_teacher_average_salary(session)
        staff = staff_service.get_state_staff(session)
        class_sizes = class_size_service.get_state_class_size(session)
        degrees = staff_service.get_state_teacher_education(session)
    else:
        salaries = staff_service.get_district_teacher_average_salary(session, district_id=place["id"])
        staff = staff_service.get_district_staff(session, district_id=place["id"])
        class_sizes = class_size_service.get_district_class_size(session, district_id=place["id"])
        degrees = staff_service.get_district_teacher_education(session, district_id=place["id"])
    results = []
    salaries = sorted((r for r in salaries if r.get("salary")), key=lambda r: r["year"])
    if salaries:
        latest = salaries[-1]["year"]
        adjusted = f"In {school_year(latest)} dollars"
        results.append(dataset(
            f"Average teacher salary, {place['name']}", "dollars",
            ["School year", "Average salary", adjusted],
            [[school_year(r["year"]), round(r["salary"]), in_dollars_of(r["salary"], r["year"], latest)] for r in salaries],
            page, f"The last column adjusts for inflation into {school_year(latest)} dollars (consumer price index), as the page's inflation switch does.",
            key="salary",
        ))
    if place["level"] == "district":
        results.extend(_salary_schedule(session, place, page))
    by_year: Dict[int, dict] = defaultdict(dict)
    for row in staff:
        by_year[row["year"]][row["staff_type"]["name"]] = row["value"]
    if by_year:
        types = ["Teacher", "Instruction Support", "Specialist", "Librarian", "Admin Support", "All Other Support"]
        results.append(dataset(
            f"Staff (full-time equivalents), {place['name']}", "count",
            ["School year", *types],
            [[school_year(year), *(_round(by_year[year].get(t)) for t in types)] for year in sorted(by_year)],
            page,
        ))
    results.extend(_degrees(degrees, {year: values.get("Teacher") for year, values in by_year.items()}, place, page))
    size_rows = [[school_year(_field(r, "year")), _field(r, "all_grades"), _field(r, "grades_1_2"), _field(r, "grades_3_4"), _field(r, "grades_5_8")]
                 for r in sorted(class_sizes, key=lambda r: _field(r, "year"))]
    if size_rows:
        results.append(dataset(
            f"Average class size, {place['name']}", "number",
            ["School year", "All grades", "Grades 1-2", "Grades 3-4", "Grades 5-8"], size_rows, page, key="class_size",
        ))
    return results


def _degrees(rows: list, teachers: Dict[int, Optional[float]], place: dict, page: str) -> List[dict]:
    """Teachers by highest degree, as full-time equivalents and shares, by year."""
    by_year: Dict[int, Dict[str, float]] = defaultdict(dict)
    for row in rows:
        name = DEGREES.get(row["teacher_type"]["name"], row["teacher_type"]["name"])
        by_year[row["year"]][name] = (by_year[row["year"]].get(name) or 0) + (row["value"] or 0)
    names = [name for name in DEGREES.values() if any(name in values for values in by_year.values())]
    out = []
    for year in sorted(by_year):
        total = sum(by_year[year].values())
        if not total or (teachers.get(year) and total > teachers[year] * MAX_DEGREE_COUNT_RATIO):
            continue
        graduate = sum(by_year[year].get(name) or 0 for name in ("Master's", "Beyond master's"))
        out.append([school_year(year), *(_round(by_year[year].get(name)) for name in names), _share(graduate, total)])
    if not out:
        return []
    return [dataset(
        f"Teachers by highest degree, {place['name']}", "count", ["School year", *names, "Share with a master's or more"], out, page,
        "Full-time-equivalent teachers by their highest degree. Years whose degree counts add up to far more teachers than the staffing report are left out.",
        {"Share with a master's or more": "percent"}, key="degrees",
    )]


def _salary_schedule(session: Session, place: dict, page: str) -> List[dict]:
    """A district's teacher salary schedule: starting (first step) and top salaries for each band."""
    bands: Dict[int, dict] = defaultdict(dict)
    for row in staff_service.get_district_teacher_salary_band(session, district_id=place["id"]):
        bands[row["year"]][row["salary_band_type"]["name"]] = row
    if not bands:
        return []
    latest = max(bands)

    def pay(year: int, band: str, end: str) -> Optional[float]:
        row = bands[year].get(band)
        return _round(row[end], 0) if row and row.get(end) else None
    results = [dataset(
        f"Teacher starting and top salaries by year, {place['name']}", "dollars",
        ["School year", "Starting, bachelor's", "Top, bachelor's", "Starting, master's", "Top, master's"],
        [[school_year(year), pay(year, "BA", "min_salary"), pay(year, "BA", "max_salary"), pay(year, "MA", "min_salary"), pay(year, "MA", "max_salary")]
         for year in sorted(bands)],
        page, "From the district's teacher salary schedule: starting is the first step, top is the last. Not adjusted for inflation.",
        key="schedule",
    )]
    results.append(dataset(
        f"Teacher salary schedule, {school_year(latest)}, {place['name']}", "dollars",
        ["Degree", "Starting salary", "Top salary", "Steps"],
        [[row["salary_band_type"]["description"], _round(row["min_salary"], 0), _round(row["max_salary"], 0), row.get("steps")]
         for _, row in sorted(bands[latest].items(), key=lambda item: item[1]["salary_band_type"]["id"])],
        page, "Each degree level's pay range on the schedule; steps are the yearly raises from starting to top.",
        {"Steps": "number"},
    ))
    return results


def _safety(session: Session, place: dict) -> List[dict]:
    page = page_for(place, "safety")
    level, place_id = place["level"], place["id"]
    # Each safety report for the place: the service's state_, district_ or school_ method of that name
    where = {} if level == "state" else {f"{level}_id": place_id}

    def report(name: str) -> List[dict]:
        return getattr(safety_service, f"get_{level}_{name}")(session, **where)
    truancy, enrollment, bullying, harassment = report("truancy"), report("safety_enrollment"), report("bullying"), report("harassment")
    discipline = report("discipline_counts")
    students = {row["year"]: row["total_enrollment"] for row in enrollment}
    results = []
    rows = []
    for row in sorted(truancy, key=lambda r: r["year"]):
        total = students.get(row["year"])
        rows.append([school_year(row["year"]), row["count"], _round(100 * row["count"] / total) if total else None])
    if rows:
        results.append(dataset(
            f"Students who were truant, {place['name']}", "count",
            ["School year", "Truant students", "Share of students"], rows, page,
            "Students with 10 or more half-days of unexcused absence.",
            {"Share of students": "percent"}, key="truancy",
        ))
    reports: Dict[int, List[float]] = defaultdict(lambda: [0, 0])
    for row in bullying:
        reports[row["year"]][0] += row.get("reported") or 0
        reports[row["year"]][1] += row.get("investigated_actual") or 0
    if reports:
        results.append(dataset(
            f"Bullying reports, {place['name']}", "count",
            ["School year", "Reported", "Confirmed after investigation", "Reports per 1,000 students"],
            [[school_year(year), reported, confirmed, _per_thousand(reported, students.get(year))] for year, (reported, confirmed) in sorted(reports.items())],
            page, "Bullying and cyber-bullying reports schools made to the state; per 1,000 students enrolled.",
            {"Reports per 1,000 students": "number"}, key="bullying",
        ))
    incidents: Dict[int, float] = defaultdict(float)
    by_kind: Dict[str, float] = defaultdict(float)
    latest = max((row["year"] for row in harassment), default=None)
    for row in harassment:
        incidents[row["year"]] += row.get("incident_count") or 0
        if row["year"] == latest:
            by_kind[row["classification"]["name"]] += row.get("incident_count") or 0
    if incidents:
        results.append(dataset(
            f"Harassment incidents, {place['name']}", "count",
            ["School year", "Incidents", "Incidents per 1,000 students"],
            [[school_year(year), count, _per_thousand(count, students.get(year))] for year, count in sorted(incidents.items())],
            page, "Harassment incidents schools reported, all kinds together.",
            {"Incidents per 1,000 students": "number"},
        ))
        results.append(dataset(
            f"Harassment incidents by kind, {school_year(latest)}, {place['name']}", "count",
            ["Kind", "Incidents"], [[kind, count] for kind, count in sorted(by_kind.items(), key=lambda item: -item[1])], page,
            "Kinds as the state classifies them (race, sex, disability, sexual orientation and others).",
        ))
    actions: Dict[int, dict] = defaultdict(dict)
    for row in discipline:
        actions[row["year"]][row["count_type"]["name"]] = row.get("count")
    if actions:
        names = {"Who Received In-School Suspensions": "In-school suspensions", "Who Received Out-of-School Suspensions": "Out-of-school suspensions", "Who Were Expelled": "Expelled"}
        results.append(dataset(
            f"Students suspended or expelled, {place['name']}", "count",
            ["School year", *names.values()],
            [[school_year(year), *(actions[year].get(name) for name in names)] for year in sorted(actions)],
            page, "Students who received at least one suspension, or were expelled, during the year.",
        ))
    results.extend(_by_kind(
        report("discipline_incidents"), "incident_type", students, None,
        f"Incidents that led to a suspension, by kind, {place['name']}", page,
        "Incidents schools reported that resulted in a suspension, by the state's kinds.",
    ))
    results.extend(_by_kind(
        report("bullying_classifications"), "classification_type", students, None,
        f"Confirmed bullying incidents by what they were based on, {place['name']}", page,
        "Confirmed bullying incidents by the basis schools reported; an incident can have more than one.",
    ))
    results.extend(_by_kind(
        report("bullying_impacts"), "impact_type", students, None,
        f"Confirmed bullying incidents by what they involved, {place['name']}", page,
        "Confirmed bullying incidents by what schools reported they involved; an incident can involve more than one.",
    ))
    return results + _serious_incidents(report("safety"), students, place, page) + _restraint(report("restraint"), report("seclusion"), students, place, page)


def _by_kind(rows: List[dict], kind: str, students: Dict[int, int], labels: Optional[Dict[str, str]], title: str, page: str, note: str) -> List[dict]:
    """Counts of one safety report by kind and year: rows are kinds, columns the years the place
    reported to the state (zero where it reported none of a kind)."""
    counts: Dict[str, Dict[int, float]] = defaultdict(lambda: defaultdict(float))
    for row in rows:
        name = row[kind]["name"]
        counts[(labels or {}).get(name, name)][row["year"]] += row.get("count") or 0
    years = sorted(set(students) | {year for values in counts.values() for year in values})
    if not counts:
        return []
    order = sorted(counts, key=lambda name: (-sum(counts[name].values()), name))
    return [dataset(
        title, "count", ["Kind", *(school_year(year) for year in years)],
        [[name, *(round(counts[name].get(year, 0)) for year in years)] for name in order], page,
        note + " Zero means the place reported none that year.",
    )]


def _serious_incidents(rows: List[dict], students: Dict[int, int], place: dict, page: str) -> List[dict]:
    """Serious incidents (firearms, assaults, robberies and others) by year, and by kind."""
    firearms: Dict[int, float] = defaultdict(float)
    other: Dict[int, float] = defaultdict(float)
    for row in rows:
        label = INCIDENTS.get(row["safety_type"]["name"], row["safety_type"]["name"])
        (firearms if label.startswith("Firearm") else other)[row["year"]] += row.get("count") or 0
    if not rows:
        return []
    years = sorted(set(students) | set(firearms) | set(other))
    return [
        dataset(
            f"Serious safety incidents by year, {place['name']}", "count",
            ["School year", "Firearms incidents", "Other serious incidents", "All serious incidents"],
            [[school_year(year), round(firearms[year]), round(other[year]), round(firearms[year] + other[year])] for year in years], page,
            "Serious incidents schools reported to the state: firearms incidents, and assaults, robberies, arsons and homicides. "
            "Zero means the place reported none that year.", key="incidents",
        ),
        *_by_kind(rows, "safety_type", students, INCIDENTS, f"Serious safety incidents by kind, {place['name']}", page,
                  "Serious incidents schools reported to the state, by kind."),
    ]


def _restraint(restraints: List[dict], seclusions: List[dict], students: Dict[int, int], place: dict, page: str) -> List[dict]:
    """Restraints and seclusions by year, with rates per 1,000 students."""
    held = {row["year"]: row.get("generated") or 0 for row in restraints}
    isolated = {row["year"]: row.get("generated") or 0 for row in seclusions}
    years = sorted(set(held) | set(isolated))
    if not years:
        return []
    return [dataset(
        f"Restraints and seclusions, {place['name']}", "count",
        ["School year", "Restraints", "Seclusions", "Restraints per 1,000 students", "Seclusions per 1,000 students"],
        [[school_year(year), held.get(year), isolated.get(year), _per_thousand(held.get(year), students.get(year)),
          _per_thousand(isolated.get(year), students.get(year))] for year in years], page,
        "Times school staff physically held (restraint) or isolated (seclusion) a student, from the reports schools file with the state. "
        "One student can be counted many times. Per 1,000 students enrolled.",
        {"Restraints per 1,000 students": "number", "Seclusions per 1,000 students": "number"}, key="restraint",
    )]


def _efa(session: Session, place: dict) -> List[dict]:
    if place["level"] == "school":
        raise DataToolError("Education Freedom Account figures are by town and district, and statewide; ask for the district.")
    page = page_for(place, "efa")
    types = _once(session, "efa_types", lambda: education_freedom_account_service.get_entry_types_with_values(session))
    names = {t.id: t.name for t in types}
    amounts = {(t.id, t.year): t.value for t in types}
    counts: Dict[int, Dict[int, float]] = defaultdict(lambda: defaultdict(float))  # year -> aid type -> students
    by_town: Dict[int, Dict[int, float]] = defaultdict(lambda: defaultdict(float))  # year -> town -> students
    if place["level"] == "state":
        for row in education_freedom_account_service.get_state_entries(session):
            counts[_field(row, "year")][_field(row, "education_freedom_account_entry_type_id_fk")] += _field(row, "value") or 0
    else:
        try:
            entries = education_freedom_account_service.get_entries(session, district_id=place["id"])
        except HTTPException:
            entries = []
        for row in entries:
            counts[row.year][row.education_freedom_account_entry_type_id_fk] += row.value or 0
            if row.education_freedom_account_entry_type_id_fk == EFA_STUDENTS_TYPE:
                by_town[row.year][row.town_id_fk] += row.value or 0
    if not counts:
        return []
    latest = max(counts)

    def cost(year: int) -> Optional[float]:
        priced = [(students, amounts.get((type_id, year))) for type_id, students in counts[year].items()]
        return round(sum(students * amount for students, amount in priced if amount is not None)) if any(a is not None for _, a in priced) else None

    students = {year: counts[year].get(EFA_STUDENTS_TYPE) for year in counts}
    columns = ["School year", "EFA students", "Extra: low-income", "Extra: special education", "Estimated state cost"]
    column_units = {"Estimated state cost": "dollars"}
    public: Dict[int, float] = defaultdict(float)
    town_public: Dict[int, Dict[int, float]] = defaultdict(lambda: defaultdict(float))
    if place["level"] == "district":
        for row in enrollment_service.get_town_enrollments(session, district_id=place["id"]):
            public[_field(row, "year")] += _field(row, "enrollment") or 0
            town_public[_field(row, "year")][_field(row, "town_id_fk")] += _field(row, "enrollment") or 0
        columns.append("Share of public school students")
        column_units["Share of public school students"] = "percent"
    rows = []
    for year in sorted(counts):
        row = [school_year(year), _round(students[year], 0), _round(counts[year].get(EFA_LOW_INCOME_TYPE), 0), _round(counts[year].get(EFA_SPECIAL_EDUCATION_TYPE), 0), cost(year)]
        if place["level"] == "district":
            row.append(_share(students[year], public.get(year)))
        rows.append(row)
    where = "statewide" if place["level"] == "state" else f"in the {place['name']} district's towns"
    results = [dataset(
        f"Education Freedom Account (EFA) students, {place['name']}", "count", columns, rows, page,
        "EFAs are state-funded accounts families use for private school, homeschool and other approved costs. Every EFA student gets a base amount; extra columns count students who also get that extra aid. "
        f"The estimated state cost is each aid's students times that year's per-student amount, not actual payments. Counts are students living {where}; the latest year is the state's preliminary count."
        + (" The share compares EFA students with public school students living in the same towns, not with all children." if place["level"] == "district" else ""),
        column_units, key="efa_students",
    )]
    aid_rows = [[EFA_AID.get(names.get(type_id), names.get(type_id)), _round(n, 0), amounts.get((type_id, latest)),
                 round(n * amounts[(type_id, latest)]) if (type_id, latest) in amounts else None]
                for type_id, n in sorted(counts[latest].items())]
    results.append(dataset(
        f"EFA aid by type, {school_year(latest)}, {place['name']}", "dollars",
        ["Aid", "Students", "Per student", "Estimated total"], aid_rows, page,
        "Students can get more than one kind of extra aid; the base amount's students are the number of EFA students.",
        {"Students": "count"},
    ))
    if place["level"] == "district" and len({town for year in by_town for town in by_town[year]}) > 1:
        towns = {t.id: t.name for t in location_service.get_towns(session)}
        results.append(dataset(
            f"EFA students by town, {school_year(latest)}, {place['name']}", "count",
            ["Town", "EFA students", "Public school students", "Share of public school students"],
            [[towns.get(town, str(town)), _round(n, 0), town_public[latest].get(town) or None, _share(n, town_public[latest].get(town))]
             for town, n in sorted(by_town[latest].items(), key=lambda item: -item[1])],
            page, "Public school students are those living in the town, counted on October 1.",
            {"Share of public school students": "percent"},
        ))
    return results


# -------------------- Question 2 --------------------

QUESTION_TWO_NOTE = (
    "Ballot Question 2 (HB 1300, 2026 chapter 324): a school district adopts the school property tax cap when 60% or more of the "
    "votes in all its towns are yes, and an SAU adopts the 6% cap on its central-office spending when 60% or more of the votes "
    "across all its towns are yes. A town's own vote decides neither on its own."
)
UNOFFICIAL_NOTE = (
    " These results are unofficial: a district's result is final once its school board ratifies its towns' results and reports "
    "them to the Department of Revenue Administration."
)
SAU_LISTING_NOTE = (
    " The SAU totals are as WMUR lists them, each town under one SAU; where that leaves a town out or puts one in the wrong SAU, "
    "the SAU's note says so."
)


@lru_cache(maxsize=1)
def _question_two_elections() -> dict:
    return load_config("question_two_config.yaml")["elections"]


def _question_two_source(year: int) -> Optional[dict]:
    """The page an election's results come from, shown as the answer's source."""
    election = _question_two_elections().get(year)
    if not election:
        return None
    host = urlparse(election["source_url"]).netloc.lower()
    return {"label": election["source_label"], "url": election["source_url"], "site": host[4:] if host.startswith("www.") else host,
            "as_of": str(election["as_of"])}


def _yes_no(value: bool) -> str:
    return "Yes" if value else "No"


def _unofficial(rows: list) -> str:
    return "" if all(row.is_official for row in rows) else UNOFFICIAL_NOTE


def _notes(rows: list) -> str:
    """The rows' own notes, for a dataset's note."""
    return "".join(f" {row.note}" for row in rows if row.note)


def _question_two(session: Session, place: dict) -> List[dict]:
    """Question 2 results: for a district, its vote, its SAU's and its towns'; for the state, every
    district's and SAU's. There's no page for these on the site yet, so each dataset carries its
    source instead."""
    if place["level"] == "district":
        return _district_question_two(session, place)
    districts = question_two_service.get_district_results(session)
    if not districts:
        return []
    saus = question_two_service.get_sau_results(session)
    latest = max(row.year for row in districts)
    districts = [row for row in districts if row.year == latest]
    saus = [row for row in saus if row.year == latest]
    # SAUs with a voting district but no total in the results (Hampton's SAU 90 in 2026)
    sau_of = {d.id: _field(d, "sau_id_fk") for d in location_service.get_districts(session, is_public=True)}
    missing = sorted({sau_of.get(row.district_id) for row in districts} - {row.sau_id for row in saus} - {None})
    note = QUESTION_TWO_NOTE + _unofficial(districts)
    sau_note = note + SAU_LISTING_NOTE + (f" The results have no total for SAU {', SAU '.join(map(str, missing))}." if missing else "")
    results = [
        dataset(
            f"Question 2 results statewide, {latest}", "count",
            ["Cap", "Voted on it", "Adopted it", "Didn't adopt it", "Official results"],
            [["School tax cap (school districts)", len(districts), sum(r.passed for r in districts), sum(not r.passed for r in districts),
              _yes_no(all(r.is_official for r in districts))],
             ["SAU spending cap (SAUs)", len(saus), sum(r.passed for r in saus), sum(not r.passed for r in saus), _yes_no(all(r.is_official for r in saus))]],
            None, note + " Votes aren't added up statewide: a town's votes count toward each school district it's in, such as its own district and a cooperative district.",
        ),
        dataset(
            f"Question 2 results by school district, {latest}, highest yes share first", "count",
            ["District", "Yes votes", "No votes", "Yes share", "Adopted the school tax cap"],
            [[row.district_name, row.yes_votes, row.no_votes, row.yes_percentage, _yes_no(row.passed)]
             for row in sorted(districts, key=lambda row: (-row.yes_percentage, row.district_name))],
            None, note, {"Yes share": "percent"},
        ),
        dataset(
            f"Question 2 results by SAU, {latest}, highest yes share first", "count",
            ["SAU", "School districts", "Yes votes", "No votes", "Yes share", "Adopted the SAU spending cap", "Note"],
            [[f"SAU {row.sau_id}", "; ".join(row.districts), row.yes_votes, row.no_votes, row.yes_percentage, _yes_no(row.passed), row.note or ""]
             for row in sorted(saus, key=lambda row: (-row.yes_percentage, row.sau_id))],
            None, sau_note, {"Yes share": "percent"},
        ),
    ]
    for item in results:
        item["source"] = _question_two_source(latest)
    return results


def _towns_of(session: Session, result) -> tuple:
    """The towns whose votes make up a district's total, each with its own votes, and a note. A part
    of a town (the part of Concord in Merrimack Valley) is the district's total less its whole towns."""
    votes = {row.town_name: row for row in question_two_service.get_town_results(session, year=result.year)}
    rows, parts = [], []
    for name in result.towns:
        town = votes.get(name)
        if town:
            rows.append([name, town.yes_votes, town.no_votes, town.yes_percentage])
        else:
            parts.append(name)
            rows.append([name, None, None, None])
    note = ""
    if len(parts) == 1:
        yes = result.yes_votes - sum(row[1] for row in rows if row[1] is not None)
        no = result.no_votes - sum(row[2] for row in rows if row[2] is not None)
        if yes >= 0 and no >= 0 and yes + no:
            rows[[row[0] for row in rows].index(parts[0])][1:] = [yes, no, _round(100 * yes / (yes + no))]
            note = f" {parts[0]}: the district's total less its other towns (derived)."
    return rows, note


def _district_question_two(session: Session, place: dict) -> List[dict]:
    """A district's Question 2 vote by election, its SAU's vote on the spending cap, and its towns' own votes."""
    rows = question_two_service.get_district_results(session, district_id=place["id"])
    if not rows:
        raise DataToolError(f"{place['name']} isn't a school district that voted on Question 2; use find_places for the school districts of the towns it serves.")
    latest = max(row.year for row in rows)
    sau_id = next((_field(d, "sau_id_fk") for d in location_service.get_districts(session, is_public=True) if d.id == place["id"]), None)
    saus = question_two_service.get_sau_results(session, sau_id=sau_id) if sau_id else []
    town_rows, town_note = _towns_of(session, next(row for row in rows if row.year == latest))
    note = QUESTION_TWO_NOTE + _unofficial(rows)
    results = [dataset(
        f"Question 2 results, {place['name']}", "count",
        ["Election", "Yes votes", "No votes", "Yes share", "Adopted the school tax cap", "Official results"],
        [[str(row.year), row.yes_votes, row.no_votes, row.yes_percentage, _yes_no(row.passed), _yes_no(row.is_official)] for row in rows],
        None, note + (" For a district of several towns, its towns' votes are added together." if len(town_rows) > 1 else "") + _notes(rows)
        + ("" if saus or not sau_id else f" The results have no total for its SAU, SAU {sau_id}."),
        {"Yes share": "percent"}, key="question_two",
    )]
    if saus:
        results.append(dataset(
            f"Question 2 SAU spending cap, SAU {sau_id} ({'; '.join(saus[-1].districts)})", "count",
            ["Election", "Yes votes", "No votes", "Yes share", "Adopted the SAU spending cap", "Official results"],
            [[str(row.year), row.yes_votes, row.no_votes, row.yes_percentage, _yes_no(row.passed), _yes_no(row.is_official)] for row in saus],
            None, note + SAU_LISTING_NOTE + _notes(saus), {"Yes share": "percent"}, key="question_two_sau",
        ))
    if len(town_rows) > 1:
        results.append(dataset(
            f"Question 2 votes by town, {latest}, {place['name']}", "count",
            ["Town", "Yes votes", "No votes", "Yes share"], town_rows,
            None, note + " The towns whose votes make up the district's total, as the results count them, each with its own vote, "
            "which counts toward each school district the town is in." + town_note,
            {"Yes share": "percent"},
        ))
    for item in results:
        item["source"] = _question_two_source(latest)
    return results


# -------------------- Child care --------------------

CHILD_CARE_NOTE = (
    "Programs in NH DHHS's Child Care Search, counted in the town where each one is, so families also use programs in nearby towns. "
    "Licensed places are the most children a program's license allows at once, not how many attend or how many places are open; "
    "license-exempt programs count as programs but not toward licensed places. Age groups are as each program lists them in the search. "
    "Openings are what programs last reported on their own pages, each on its own date; a program that reported none adds nothing."
)
# (column, totals field)
CHILD_CARE_TOTALS = [
    ("Programs", "programs"), ("Licensed programs", "licensed_programs"), ("Licensed places", "licensed_capacity"),
    ("Infant places", "infant_capacity"), ("Toddler places", "toddler_capacity"),
    ("Programs listing infants", "infant_programs"), ("Programs listing toddlers", "toddler_programs"),
    ("Programs listing preschoolers", "preschool_programs"), ("Programs listing school-age children", "school_age_programs"),
    ("Infant openings", "infant_vacancies"), ("Toddler openings", "toddler_vacancies"),
    ("Preschool openings", "preschool_vacancies"), ("School-age openings", "school_age_vacancies"),
]
# By town: without licensed programs and openings
CHILD_CARE_BY_TOWN = [(column, name) for column, name in CHILD_CARE_TOTALS if name != "licensed_programs" and not name.endswith("vacancies")]
CHILD_CARE_TYPES = {
    "Licensed Group Child Care Program": "Licensed group program",
    "Licensed Family Child Care Program": "Licensed family home",
    "License Exempt Family Child Care Program": "License-exempt family home",
    "License Exempt Facility": "License-exempt facility",
}
AGE_GROUP_FLAGS = [("infant", "infants"), ("toddler", "toddlers"), ("preschool", "preschoolers"), ("school_age", "school-age children")]
DAY_NAMES = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
RATE_PERIODS = {"hourly": "hour", "daily": "day", "weekly": "week", "monthly": "month"}
MAX_PROGRAMS = 50  # a district's programs, the most places first (Manchester has 47)
MAX_RATES = 100  # the listed programs' rates (Manchester's have 84)


@lru_cache(maxsize=1)
def _child_care_config() -> dict:
    return load_config("child_care_config.yaml")


def _child_care_source(as_of) -> dict:
    """The search a download comes from, shown as the answer's source."""
    url = _child_care_config()["search_page"]
    return {"label": "NH DHHS Child Care Search", "url": url, "site": urlparse(url).netloc.lower(), "as_of": as_of.isoformat()}


def _age(months: Optional[float]) -> Optional[str]:
    """An age the search gives in months, in words: 1.4 -> "6 weeks", 18 -> "18 months", 33 -> "2 years 9 months"."""
    if months is None:
        return None
    if months < 3:
        return f"{round(months * 52 / 12)} weeks"
    if months < 24:
        return f"{round(months)} months"
    years, rest = divmod(round(months), 12)
    return f"{years} years" + (f" {rest} months" if rest else "")


def _ages(program) -> Optional[str]:
    low, high = _age(program.min_age_months), _age(program.max_age_months)
    if low and high:
        return f"{low} to {high}"
    return f"up to {high}" if high else f"from {low}" if low else None


def _clock(value) -> str:
    return f"{value.hour % 12 or 12}:{value.minute:02d} {'AM' if value.hour < 12 else 'PM'}"


def _open_hours(rows: list) -> Optional[str]:
    """When a program is open, from its page's schedules: its earliest opening and latest closing, and its days.
    A session that closes before it opens (overnight care, or 4:30 AM for 4:30 PM) is left out of the range and
    flagged, unless every session is like that."""
    rows = [row for row in rows if row.opens and row.closes]
    if not rows:
        return None
    days = sorted({row.day_of_week for row in rows})
    named = "Mon-Fri" if days == [1, 2, 3, 4, 5] else ", ".join(DAY_NAMES[day - 1] for day in days)
    within = [row for row in rows if row.closes > row.opens] or rows
    flag = "" if len(within) == len(rows) and within[0].closes > within[0].opens else " (a closing time before the opening time, as listed)"
    return f"{_clock(min(row.opens for row in within))} to {_clock(max(row.closes for row in within))}, {named}{flag}"


def _address(program) -> Optional[str]:
    """A program's street address as the search gives it: "1 Main St, North Conway, NH 03860"."""
    place = ", ".join(part for part in ((program.city or "").strip().title(), f"NH {program.zip or ''}".strip()) if part)
    return f"{program.street.strip()}, {place}" if program.street else None


def _program_town(program) -> Optional[str]:
    """A program's town, with the village its address gives: "Conway (North Conway)"."""
    city = (program.city or "").strip().title()
    return f"{program.town_name} ({city})" if city and program.town_name and city.lower() != program.town_name.lower() else program.town_name


def _child_care_totals(rows: list, as_of) -> dict:
    """Town totals added up for one download: a district's towns, or several towns."""
    totals = {"as_of": as_of}
    for _, name in CHILD_CARE_TOTALS:
        values = [_field(row, name) for row in rows if _field(row, name) is not None]
        # No programs: none of anything, except openings, which only programs report
        totals[name] = sum(values) if values else None if rows or name.endswith("vacancies") else 0
    return totals


def _by_town(towns: list, totals: Dict[int, object]) -> list:
    """A row per town, with zeros for a town with no programs."""
    empty = _child_care_totals([], None)
    return [[town.name, *(_field(totals.get(town.id, empty), name) for _, name in CHILD_CARE_BY_TOWN)]
            for town in sorted(towns, key=lambda town: (-(_field(totals.get(town.id, empty), "licensed_capacity") or 0), town.name))]


def _child_care(session: Session, place: dict) -> List[dict]:
    """Licensed child care: for the state, totals, by county and typical weekly rates; for a district, its
    towns' totals (by town too), each program with its places, ages, openings and hours, the rates they
    list, and the other towns in its SAU. There's no page for these on the site yet, so each dataset
    carries its source instead."""
    state = child_care_service.get_state_totals(session)
    if not state:
        return []
    latest = state[-1].as_of
    total_columns = ["As of", *(column for column, _ in CHILD_CARE_TOTALS)]
    if place["level"] == "state":
        totals = state
    else:
        by_download = defaultdict(list)
        for row in child_care_service.get_town_totals(session, district_id=place["id"]):
            by_download[row.as_of].append(row)
        by_download.setdefault(latest, [])
        totals = [_child_care_totals(rows, as_of) for as_of, rows in sorted(by_download.items())]
    results = [dataset(
        f"Child care programs and places, {place['name']}", "count", total_columns,
        [[_field(row, "as_of").isoformat(), *(_field(row, name) for _, name in CHILD_CARE_TOTALS)] for row in totals],
        None, CHILD_CARE_NOTE + (" Each row is one download of the search." if len(totals) > 1 else ""), key="child_care_totals",
    )]
    # An email a program hides on its page is left out, as its page leaves it out
    programs = child_care_service.get_programs(session, district_id=None if place["level"] == "state" else place["id"], hide_hidden_email=True)

    if place["level"] == "state":
        counties: Dict[str, list] = defaultdict(list)
        for program in programs:
            counties[program.county or "Not given"].append(program)
        results.append(dataset(
            f"Child care by county, {latest.isoformat()}", "count",
            ["County", "Programs", "Licensed places", "Infant places", "Toddler places"],
            [[county, len(found), sum(p.capacity for p in found if p.is_licensed), sum(p.infant_capacity or 0 for p in found),
              sum(p.toddler_capacity or 0 for p in found)]
             for county, found in sorted(counties.items(), key=lambda item: -sum(p.capacity for p in item[1] if p.is_licensed))],
            None, CHILD_CARE_NOTE,
        ))
        weekly: Dict[str, list] = defaultdict(list)
        for rate in child_care_service.get_rates(session, [p.id for p in programs]):
            if rate.period == "weekly":
                weekly[rate.age_group].append((rate.program_id_fk, float(rate.amount)))
        rows = []
        for age_group in ("Infant", "Toddler", "Preschool", "School Age"):
            # A program's lowest weekly rate for the age group, when it lists several schedules
            lowest: Dict[int, float] = {}
            for program_id, amount in weekly.get(age_group, []):
                lowest[program_id] = min(amount, lowest.get(program_id, amount))
            amounts = sorted(lowest.values())
            if len(amounts) >= 4:
                quarter, _, three_quarters = quantiles(amounts, n=4)
                rows.append([age_group, len(amounts), round(median(amounts)), round(quarter), round(three_quarters)])
        if rows:
            results.append(dataset(
                f"Weekly child care rates programs list, statewide, {latest.isoformat()}", "dollars",
                ["Age group", "Programs listing a weekly rate", "Median weekly rate", "Lower quarter", "Upper quarter"], rows, None,
                "Derived from the weekly rates programs list on their DHHS pages (each program's lowest for the age group): half the "
                "programs list less than the median, a quarter less than the lower quarter and a quarter more than the upper quarter. "
                "Many programs list no rate or list one by the hour, day or month, and a few listed rates look like entry errors; "
                "the middle figures aren't moved much by those.",
                {"Programs listing a weekly rate": "count"},
            ))
    else:
        towns = location_service.get_towns(session, district_id=place["id"])
        latest_by_town = {row.town_id: row for row in child_care_service.get_town_totals(session, as_of=latest.isoformat())}
        by_town_columns = ["Town", *(column for column, _ in CHILD_CARE_BY_TOWN)]
        if len(towns) > 1:
            results.append(dataset(
                f"Child care by town, {latest.isoformat()}, {place['name']}", "count", by_town_columns,
                _by_town(towns, latest_by_town), None, CHILD_CARE_NOTE,
            ))
        shown = sorted(programs, key=lambda p: (-p.capacity, p.name))[:MAX_PROGRAMS]
        shown.sort(key=lambda p: (p.town_name or "", -p.capacity, p.name))
        names = {p.id: p.name.strip() for p in shown}
        if shown:
            hours: Dict[int, list] = defaultdict(list)
            for row in child_care_service.get_hours(session, [p.id for p in shown]):
                hours[row.program_id_fk].append(row)
            results.append(dataset(
                f"Child care programs, {latest.isoformat()}, {place['name']}", "count",
                ["Program", "Town", "Type", "Licensed places", "Infant places", "Toddler places", "Ages", "Age groups",
                 "Availability", "Infant openings", "Toddler openings", "Preschool openings", "School-age openings", "Openings updated",
                 "Takes the NH Child Care Scholarship", "Head Start", "Hours"],
                [[names[p.id], _program_town(p), CHILD_CARE_TYPES.get(p.program_type, p.program_type), p.capacity if p.is_licensed else None,
                  p.infant_capacity, p.toddler_capacity, _ages(p),
                  ", ".join(label for flag, label in AGE_GROUP_FLAGS if getattr(p, flag)) or None, p.availability,
                  p.infant_vacancies, p.toddler_vacancies, p.preschool_vacancies, p.school_age_vacancies,
                  p.vacancies_updated.isoformat() if p.vacancies_updated else None, _yes_no(p.accepts_scholarship),
                  _yes_no(bool(p.head_start or p.early_head_start)), _open_hours(hours[p.id])] for p in shown],
                None, CHILD_CARE_NOTE + " Age groups come from the program's listing, or where it lists none from its license or age range; "
                "a program listing infants with no infant places, or with an age range starting at 3, may not take infants. "
                "Hours are a program's earliest opening and latest closing on the days it's open."
                + (f" These are the {MAX_PROGRAMS} with the most places of the {len(programs)} programs." if len(programs) > MAX_PROGRAMS else ""),
            ))
            results.append(dataset(
                f"How to reach the child care programs, {place['name']}", "count",
                ["Program", "Town", "Address", "Phone", "Email", "Main contact"],
                [[names[p.id], _program_town(p), _address(p), p.phone, p.email, p.main_contact] for p in shown],
                None, "As each program lists them in NH DHHS's Child Care Search. A program that hides its email on its page has none here.",
            ))
            rates = child_care_service.get_rates(session, [p.id for p in shown])
            by_id = {p.id: p for p in shown}
            if rates:
                results.append(dataset(
                    f"Child care rates programs list, {place['name']}", "dollars", ["Program", "Town", "Age group", "Rate", "Per"],
                    [[names[rate.program_id_fk], _program_town(by_id[rate.program_id_fk]), rate.age_group, float(rate.amount), RATE_PERIODS[rate.period]]
                     for rate in rates[:MAX_RATES]],
                    None, "As each program lists them on its DHHS page, which may be out of date; a program can list several schedules "
                    "(full or part time), each with its own rates. A few listed rates look like entry errors, such as a weekly rate in the "
                    "thousands, so check unusual ones with the program." + (f" The first {MAX_RATES} of {len(rates)} rates." if len(rates) > MAX_RATES else ""),
                ))
        # Nearby towns: those of the other districts in its SAU
        districts = location_service.get_districts(session, is_public=True)
        sau_id = next((_field(d, "sau_id_fk") for d in districts if d.id == place["id"]), None)
        if sau_id:
            others = {d.id for d in districts if _field(d, "sau_id_fk") == sau_id} - {place["id"]}
            own = {town.id for town in towns}
            nearby = [town for town in location_service.get_towns(session) if set(town.district_ids or []) & others and town.id not in own]
            if nearby:
                results.append(dataset(
                    f"Child care by town in SAU {sau_id}'s other districts, {latest.isoformat()}", "count", by_town_columns,
                    _by_town(nearby, latest_by_town), None, CHILD_CARE_NOTE,
                ))
    for item in results:
        item["source"] = _child_care_source(latest)
    return results


# -------------------- Census (American Community Survey) --------------------

CENSUS_SOURCE = {"label": "U.S. Census Bureau, American Community Survey 5-year estimates",
                 "url": "https://www.census.gov/programs-surveys/acs", "site": "census.gov", "as_of": None}
CENSUS_NOTE = (
    "Census Bureau estimates from the American Community Survey, a sample survey pooled over five years. Each has a margin of "
    "error at 90% confidence: the true figure is within the margin about 9 times in 10. Reliability rates an estimate by its "
    "margin against its size: high, use with caution, or low (too uncertain to rely on); small towns often have wide margins. "
    "A change between the two five-year periods is real only where the dataset says it's significant."
)
# The summary measures, one dataset per unit: (the measures' unit, dataset key, what the title calls them, the dataset's unit)
CENSUS_GROUPS = [
    ("count", "census_counts", "people, households and homes", "count"),
    ("percent", "census_shares", "shares of people, families and homes", "percent"),
    ("dollars", "census_dollars", "incomes, home values and rents", "dollars"),
    (None, "census_other", "median age, income inequality and the age of homes", "number"),  # years, an index, a year
]
CENSUS_BY_TOWN = ["population", "children_under_18", "median_household_income", "under_18_poverty_pct", "seasonal_pct", "median_home_value"]
RELIABILITY = {"high": "High", "caution": "Use with caution", "low": "Low"}


def _census_releases(session: Session) -> tuple:
    """The latest release, and the latest one before it that doesn't overlap it (Census advises against
    comparing overlapping five-year periods)."""
    releases = acs_service.get_releases(session)
    if not releases:
        return None, None
    latest = releases[-1]
    return latest, next((r for r in reversed(releases) if r.year <= latest.year - 5), None)


def _census_group(unit: str):
    return next((group for group in CENSUS_GROUPS if group[0] == unit), CENSUS_GROUPS[-1])


def _earlier(measure: dict, unit: str, earlier, latest) -> tuple:
    """The earlier release's value and margin, in the latest release's dollars for a dollar figure, and the
    change and whether it's significant at 90% (Census's test: the change is larger than the two margins combined)."""
    compare = measure.get("compare")
    if not compare or compare["value"] is None:
        return None, None, None, None
    value, moe = compare["value"], compare["moe"]
    if unit == "dollars":
        value, moe = in_dollars_of(value, earlier.dollars_year, latest.dollars_year), in_dollars_of(moe, earlier.dollars_year, latest.dollars_year)
    if measure["value"] is None:
        return value, moe, None, None
    # The change, to the estimate's own precision (0.4389 for a Gini index, 60.5 for an age, 1980 for a year)
    places = max(len(str(number).partition(".")[2]) for number in (measure["value"], value))
    change = round(measure["value"] - value, places) if places else round(measure["value"] - value)
    significant = None if measure["moe"] is None or moe is None else abs(change) > math.sqrt(measure["moe"] ** 2 + moe ** 2)
    return value, moe, change, significant


def _census(session: Session, place: dict) -> List[dict]:
    """Census Bureau estimates for a district's area (Census maps every school district) or the state: the
    summary measures, each with its margin of error and reliability, for the latest five years and the
    five before, with whether the change is significant; and for a district of several towns, key
    measures by town. There's no page for these on the site yet, so each dataset carries its source."""
    latest, earlier = _census_releases(session)
    if latest is None:
        return []
    level, place_id = place["level"], place["id"] if place["level"] == "district" else None
    rows = acs_service.get_summary(session, level, release=latest.year, compare_to=earlier.year if earlier else None, place_id=place_id)
    if not rows:
        return []
    measures = rows[0].measures
    by_group: Dict[str, list] = defaultdict(list)
    for m in acs_service.get_measures(session):
        measure = measures[m.name] if isinstance(measures[m.name], dict) else measures[m.name].model_dump()
        before, before_moe, change, significant = _earlier(measure, m.unit, earlier, latest) if earlier else (None, None, None, None)
        by_group[_census_group(m.unit)[1]].append([
            m.label, measure["value"], measure["moe"], RELIABILITY.get(measure["reliability"]), before, change,
            None if significant is None else _yes_no(significant), m.description])
    results = []
    for _, key, what, unit in CENSUS_GROUPS:
        if not by_group[key]:
            continue
        before = f"{earlier.period}" + (f" in {latest.dollars_year} dollars" if unit == "dollars" else "") if earlier else "Earlier"
        results.append(dataset(
            f"Census estimates of {what}, {place['name']}", unit,
            ["Measure", latest.period, "Margin of error (±)", "Reliability", before, "Change", "Change is significant", "What it measures"],
            by_group[key], None,
            CENSUS_NOTE + (f" Dollars are in each period's last year's dollars; the {earlier.period} figures are shown in "
                           f"{latest.dollars_year} dollars, adjusted for inflation as the site does." if unit == "dollars" and earlier else "")
            + (" Changes in shares are in percentage points." if unit == "percent" else ""),
            key=key,
        ))
    if level == "district":
        towns = acs_service.get_summary(session, "town", release=latest.year, district_id=place["id"])
        if len(towns) > 1:
            labels = {m.name: (m.label, m.unit) for m in acs_service.get_measures(session)}
            rows = []
            for town in sorted(towns, key=lambda t: t.town_name):
                values = {name: (m if isinstance(m, dict) else m.model_dump()) for name, m in town.measures.items()}
                shaky = [f"{labels[name][0]} ({RELIABILITY[values[name]['reliability']].lower()})" for name in CENSUS_BY_TOWN
                         if values[name]["reliability"] in ("caution", "low")]
                rows.append([town.town_name, *(values[name]["value"] for name in CENSUS_BY_TOWN), "; ".join(shaky) or None])
            results.append(dataset(
                f"Census estimates by town, {latest.period}, {place['name']}", "count",
                ["Town", *(labels[name][0] for name in CENSUS_BY_TOWN), "Less reliable figures"], rows, None,
                CENSUS_NOTE + " Margins of error for each town are in that town's own figures.",
                {labels[name][0]: labels[name][1] for name in CENSUS_BY_TOWN},
            ))
    for item in results:
        item["source"] = CENSUS_SOURCE
    return results


def _compare_census(session: Session, places: List[dict]) -> dict:
    """The latest Census summary measures for several places side by side, one dataset per unit: each
    place's estimate and margin of error, with the less reliable ones named in the note."""
    latest, _ = _census_releases(session)
    found = []
    for place in places:
        rows = acs_service.get_summary(session, place["level"], release=latest.year,
                                       place_id=place["id"] if place["level"] == "district" else None) if latest else []
        if not rows:
            raise DataToolError(f"The Census has no estimates for {place['name']}.")
        name = "New Hampshire" if place["level"] == "state" else place["name"]
        found.append((name, {k: (m if isinstance(m, dict) else m.model_dump()) for k, m in rows[0].measures.items()}))
    by_group: Dict[str, list] = defaultdict(list)
    shaky: Dict[str, list] = defaultdict(list)
    for m in acs_service.get_measures(session):
        key = _census_group(m.unit)[1]
        by_group[key].append([m.label, *(value for _, values in found for value in (values[m.name]["value"], values[m.name]["moe"]))])
        shaky[key] += [f"{name}: {m.label} ({RELIABILITY[values[m.name]['reliability']].lower()})"
                       for name, values in found if values[m.name]["reliability"] in ("caution", "low")]
    names = [name for name, _ in found]
    datasets = []
    for _, key, what, unit in CENSUS_GROUPS:
        if by_group[key]:
            datasets.append(dataset(
                f"Census estimates of {what}, {latest.period}: {', '.join(names)}", unit,
                ["Measure", *(column for name in names for column in (name, f"{name} ±"))], by_group[key], None,
                CENSUS_NOTE + (f" Less reliable: {'; '.join(shaky[key])}." if shaky[key] else ""),
            ))
            datasets[-1]["source"] = CENSUS_SOURCE
    return {"places": names, "datasets": datasets}


# -------------------- State adequacy aid --------------------

ADEQUACY_NOTE = (
    "NH DOE's adequate education grant calculation. For each town the state sets a cost of an adequate education for its "
    "resident students, counted the year before: a base amount per student plus extra for students eligible for free or "
    "reduced-price meals, in special education or learning English. It subtracts the statewide education property tax (SWEPT) "
    "the town raises, which stays with the town's schools, and pays the rest as the adequacy grant, never below $0, with added "
    "aid and hold-harmless grants in some years. Total state aid is the grant plus the SWEPT. Fiscal years run July to June "
    "(FY2027 is 2026-27)."
)
# A town's calculation, as (column, summary field)
ADEQUACY_STUDENTS = [("Resident students", "resident_adm"), ("Free or reduced-price meal students", "frl_adm"),
                     ("Special education students", "sped_adm"), ("English learners", "ell_adm")]
ADEQUACY_DOLLARS = [
    ("Base aid", "base_aid"), ("Free or reduced-price meal aid", "frl_aid"), ("Special education aid", "sped_aid"),
    ("English learner aid", "ell_aid"), ("Home education aid", "home_education_aid"), ("Third-grade reading aid", "grade3_reading_aid"),
    ("Cost of an adequate education", "total_cost"), ("SWEPT", "swept"), ("SWEPT above the cost", "swept_above_cost"),
    ("Extraordinary need grant", "extraordinary_need_grant"), ("Fiscal capacity disparity aid", "fiscal_capacity_disparity_aid"),
    ("Other added aid", "other_added_aid"), ("Preliminary grant", "preliminary_grant"), ("Hold-harmless grants", "hold_harmless"),
    ("Adequacy grant", "adequacy_grant"), ("Total state aid", "total_state_aid"), ("Equalized valuation", "equalized_valuation"),
]
ADEQUACY_RATES = [("Base aid per student", "base_per_pupil"), ("Extra per free or reduced-price meal student", "frl_per_pupil"),
                  ("Extra per special education student", "sped_per_pupil"), ("Extra per English learner", "ell_per_pupil"),
                  ("Extra per third grader below proficient in reading", "grade3_reading_per_pupil"),
                  ("SWEPT rate per $1,000 of property value", "swept_rate"), ("SWEPT raised statewide", "swept_statewide")]
ADEQUACY_TOWN_YEARS = 2  # a district of several towns: each town's latest years


def _fiscal_year(year: int) -> str:
    return f"FY{year}"


def _status(row) -> str:
    return f"Estimate ({_field(row, 'as_of'):%B} {_field(row, 'as_of').day}, {_field(row, 'as_of').year})" \
        if _field(row, "status") == "estimate" else "Final"


def _dollars(value) -> Optional[float]:
    return None if value is None else round(value)


def _adequacy_source(session: Session) -> dict:
    """The DOE's explanation of the latest year, shown as the answer's source."""
    latest = adequacy_aid_service.get_years(session)[-1]
    return {"label": f"NH Department of Education, adequacy aid calculation and Adequacy Grants Explained, FY{latest.fiscal_year}",
            "url": latest.explained_url or latest.summary_url, "site": "education.nh.gov", "as_of": latest.as_of.isoformat()}


def _adequacy_rates(session: Session, years: List[int]) -> dict:
    rates = []
    for year in years:
        values = {p.code: p.value for p in adequacy_aid_service.get_formula(session, year).parameters}
        rates.append([_fiscal_year(year), *(_dollars(values.get(code)) if code == "swept_statewide" else values.get(code)
                                            for _, code in ADEQUACY_RATES)])
    return dataset(
        "Adequacy aid rates by year", "dollars", ["Fiscal year", *(column for column, _ in ADEQUACY_RATES)], rates, None,
        "The amounts the law sets per student each year, and the statewide education property tax (SWEPT): its rate per $1,000 "
        "of equalized property value and what it raises statewide. Third-grade reading aid ended after FY2023.",
    )


def _adequacy_aid(session: Session, place: dict) -> List[dict]:
    """NH DOE's adequacy aid: for a district, its grant, SWEPT and total state aid by year beside the grant it
    reported, and its towns' calculations; for the state, the totals and how many towns get a grant; each
    year's rates. There's no page for these on the site yet, so each dataset carries its source."""
    years = adequacy_aid_service.get_years(session)
    if not years:
        return []
    if place["level"] == "state":
        towns = adequacy_aid_service.get_towns(session)
        granted, above = defaultdict(int), defaultdict(int)
        for town in towns:
            granted[town.fiscal_year] += bool(town.adequacy_grant)
            above[town.fiscal_year] += bool(town.swept_above_cost)
        results = [dataset(
            "State adequacy aid by year, statewide", "dollars",
            ["Fiscal year", "School year", "Status", "Resident students", "Cost of an adequate education", "SWEPT", "Adequacy grants",
             "Total state aid", "Towns with a grant", "Towns whose SWEPT is more than their cost"],
            [[_fiscal_year(row.fiscal_year), row.school_year, _status(row), _dollars(row.values.get("resident_adm_base")),
              _dollars(row.values.get("total_cost_adequate_education")), _dollars(row.swept), _dollars(row.adequacy_grant),
              _dollars(row.total_state_aid), granted[row.fiscal_year], above[row.fiscal_year]] for row in adequacy_aid_service.get_state(session)],
            None, ADEQUACY_NOTE + " Statewide figures are NH DOE's own totals.",
            {"Resident students": "count", "Towns with a grant": "count", "Towns whose SWEPT is more than their cost": "count"},
            key="adequacy_totals",
        )]
    else:
        districts = adequacy_aid_service.get_districts(session, district_id=place["id"])
        if not districts:
            return []
        results = [dataset(
            f"State adequacy aid by year, {place['name']}", "dollars",
            ["Fiscal year", "School year", "Status", "Adequacy grant", "SWEPT", "Total state aid", "Grant the district reported"],
            [[_fiscal_year(d.fiscal_year), d.school_year, _status(d), _dollars(d.adequacy_grant), _dollars(d.swept_retained),
              _dollars(d.total_state_aid), _dollars(d.reported_adequacy_grant)] for d in districts],
            None, ADEQUACY_NOTE + " The grant the district reported is the \"Adequacy Aid Grant\" in its own annual financial report "
            "(DOE-25), which comes out after the year ends." + (" A town in more than one district (a cooperative) splits its grant and "
            "SWEPT among them; the district's figures are its share." if any(d.member_towns > 1 for d in districts) else ""),
            key="adequacy_totals",
        )]
        towns = adequacy_aid_service.get_towns(session, district_id=place["id"])
        names = sorted({t.town_name for t in towns})
        if len(names) > 1:
            latest = sorted({t.fiscal_year for t in towns})[-ADEQUACY_TOWN_YEARS:]
            towns = [t for t in towns if t.fiscal_year in latest]
        rows = [[*([t.town_name] if len(names) > 1 else []), _fiscal_year(t.fiscal_year),
                 *(_round(getattr(t, field), 1) for _, field in ADEQUACY_STUDENTS),
                 *(_dollars(getattr(t, field)) for _, field in ADEQUACY_DOLLARS)]
                for t in sorted(towns, key=lambda t: (t.town_name, t.fiscal_year))]
        results.append(dataset(
            f"How the adequacy grant is figured, {', '.join(names)}" + (f", FY{latest[0]}-FY{latest[-1]}" if len(names) > 1 else ", by year"),
            "dollars", [*(["Town"] if len(names) > 1 else []), "Fiscal year", *(c for c, _ in ADEQUACY_STUDENTS), *(c for c, _ in ADEQUACY_DOLLARS)],
            rows, None,
            ADEQUACY_NOTE + " Students are average daily membership, so they can be fractions. The cost is base aid plus the extra "
            "aid; the preliminary grant is the cost less SWEPT plus added aid, never below $0; the adequacy grant adds any hold-harmless "
            "grants. Other added aid is relief aid (FY2022-FY2023), stabilization grants (through FY2023) or FY2021's additional aid. "
            "A blank is a part the DOE didn't use that year.",
            {column: "count" for column, _ in ADEQUACY_STUDENTS},
        ))
    results.append(_adequacy_rates(session, [y.fiscal_year for y in years]))
    for item in results:
        item["source"] = _adequacy_source(session)
    return results


# -------------------- Special education aid --------------------

SPECIAL_EDUCATION_AID_NOTE = (
    "NH DOE's special education aid (catastrophic aid until 2017). A district pays each high-cost student's special education "
    "costs up to a threshold, a multiple of the state average cost per pupil; the state pays a share of the costs above it, "
    "cut by the year's proration when the appropriation falls short. Aid in a fiscal year repays the school year before "
    "(FY2026 repays 2024-25 costs). The DOE gives no student counts by district."
)
SPECIAL_EDUCATION_TOP = 10  # statewide: the districts with the most aid


def _special_education_source(years: list) -> dict:
    return {"label": "NH Department of Education, special education aid by district (Other State Aid Programs)",
            "url": years[-1].page_url, "site": "education.nh.gov", "as_of": None}


def _shares(year) -> str:
    """The state's share of each band above the threshold: "80% from 3.5 to 10 times; 100% over 10 times"."""
    return "; ".join(f"{b.state_share:.0%} " + (f"from {b.from_multiple:g} to {b.to_multiple:g} times" if b.to_multiple else f"over {b.from_multiple:g} times")
                     for b in year.bands if b.state_share > 0)


def _special_education_aid(session: Session, place: dict) -> List[dict]:
    """Special education aid: for a district, its costs, entitlement and aid in each year of the DOE's files beside what
    it reported; for the state, the totals and the districts with the most aid; and each year's rules. There's no
    page for these on the site yet, so each dataset carries its source."""
    years = special_education_aid_service.get_years(session)
    if not years:
        return []
    rules = dataset(
        "How special education aid worked each year", "dollars",
        ["Fiscal year", "Costs from", "State average cost per pupil", "Threshold per student", "State's share above it", "Appropriation",
         "Proration", "Districts with aid"],
        [[_fiscal_year(y.fiscal_year), y.cost_school_year, y.state_average_cost, y.threshold_cost, _shares(y), y.appropriation,
          _round(100 * y.proration_rate, 2), y.districts] for y in years],
        None, SPECIAL_EDUCATION_AID_NOTE + " The threshold is the cost per student where state aid begins. Proration is the share "
        "of each district's entitlement the state paid; 100 means paid in full. A blank appropriation is one the DOE's file doesn't give.",
        {"Proration": "percent", "Districts with aid": "count"},
    )
    if place["level"] == "state":
        results = [dataset(
            "Special education aid by year, statewide", "dollars",
            ["Fiscal year", "Costs from", "Students reported", "Total cost", "Entitlement", "Aid paid"],
            [[_fiscal_year(y.fiscal_year), y.cost_school_year, y.students_reported, _dollars(y.total_cost), _dollars(y.entitlement),
              _dollars(y.aid_paid)] for y in years],
            None, SPECIAL_EDUCATION_AID_NOTE + " Total cost is every reported high-cost student's special education costs; "
            "entitlement is what the formula gives before proration.",
            {"Students reported": "count"}, key="special_education_aid",
        ), rules]
        latest = years[-1].fiscal_year
        top = sorted(special_education_aid_service.get_districts(session, year=latest), key=lambda d: -d.aid_paid)[:SPECIAL_EDUCATION_TOP]
        results.append(dataset(
            f"Districts with the most special education aid, FY{latest}", "dollars",
            ["District", "Total cost", "Entitlement", "Aid paid", "Share of cost the state paid"],
            [[d.district_name, _dollars(d.total_cost), _dollars(d.entitlement), _dollars(d.aid_paid), _share(d.aid_paid, d.total_cost)]
             for d in top],
            None, SPECIAL_EDUCATION_AID_NOTE, {"Share of cost the state paid": "percent"},
        ))
    else:
        found = {d.fiscal_year: d for d in special_education_aid_service.get_districts(session, district_id=place["id"])}
        missing = [_fiscal_year(y.fiscal_year) for y in years if y.fiscal_year not in found]
        rows = []
        for y in years:
            d = found.get(y.fiscal_year)
            rows.append([_fiscal_year(y.fiscal_year), y.cost_school_year, _yes_no(d is not None)] + (
                [_dollars(d.total_cost), _dollars(d.cost_below_threshold), _dollars(d.cost_above_threshold), _dollars(d.cost_over_10_times),
                 _dollars(d.entitlement), _dollars(d.aid_paid), _share(d.aid_paid, d.total_cost), _dollars(d.reported_aid)]
                if d else [None, None, None, None, None, 0, None, None]))
        results = [dataset(
            f"Special education aid by year, {place['name']}", "dollars",
            ["Fiscal year", "Costs from", "In the DOE's list", "Total cost", "Paid by the district below the threshold",
             "Costs above the threshold", "Costs over 10 times the state average", "Entitlement", "Aid paid",
             "Share of cost the state paid", "Aid the district reported"],
            rows, None, SPECIAL_EDUCATION_AID_NOTE + " Total cost is the district's costs for its students over the threshold; the "
            "district pays the part below the threshold for each student in full, and the entitlement is the state's share of the "
            "rest before proration. Aid the district reported is the special education aid in its own financial report (DOE-25), "
            "which comes out after the year ends." + (f" Not in the DOE's list in {', '.join(missing)}: the district claimed no "
            "costs over the threshold those years, so it got no aid." if missing else ""),
            {"Share of cost the state paid": "percent"}, key="special_education_aid",
        ), rules]
    for item in results:
        item["source"] = _special_education_source(years)
    return results


# -------------------- Property tax --------------------

PROPERTY_TAX_NOTE = (
    "Tax rates are dollars per $1,000 of property value. A tax year's rates are set in the fall and pay for the school year that "
    "starts then: tax year 2025 pays for 2025-26 (FY2026). Towns assess property at different shares of its market value (the "
    "equalization ratio), so compare towns, or a town's years across a revaluation, by the rates on equalized (market) value: "
    "DRA's full value rate, or the DOE's rates on equalized value. When a revaluation brings the ratio up to about 100%, the "
    "assessed rates fall without the taxes falling; the tax dollars show what changed."
)
DRA_NOTE = (
    " NH DRA's rates on assessed value: the municipal, county, local school (local education) and state education rates add up "
    "to the total. The school share is the local school and state education rates as a share of the total. The full value rate "
    "is DRA's total rate on equalized (market) value instead, from tax year 2018; it and the equalization ratio come out months "
    "after the newest year's rates. In a few small towns a rate is below zero, "
    "where a surplus was returned to taxpayers; the school share can then be below 0% or over 100%."
)
SCHOOL_TAX_NOTE = (
    " NH DOE's valuations report: the school taxes the town raises in dollars, and its rates on equalized value, which include "
    "utilities. The local school tax is everything the town raises for its school districts; where part of it goes to a "
    "cooperative, the DOE shows that part. The state education tax (SWEPT) stays with the town's schools and counts toward its "
    "adequacy aid for the next fiscal year."
)
DRA_SOURCE = {"label": "NH Department of Revenue Administration, municipal and village district tax rates",
              "url": "https://www.revenue.nh.gov/about-dra/municipal-and-property-division/municipal-and-property-reports/municipal-and-village",
              "site": "revenue.nh.gov", "as_of": None}
DOE_TAX_SOURCE = {"label": "NH Department of Education, Valuations, Property Tax Assessments and Tax Rates of School Districts",
                  "url": "https://www.education.nh.gov/who-we-are/division-of-educator-and-analytic-resources/bureau-of-education-statistics/financial-reports",
                  "site": "education.nh.gov", "as_of": None}
# DRA's rates on assessed value, as (column, field)
TAX_RATES = [("Municipal", "municipal_rate"), ("County", "county_rate"), ("Local school", "local_education_rate"),
             ("State education", "state_education_rate"), ("Total", "total_rate")]
# The DOE's dollars, and its rates on equalized value
SCHOOL_TAXES = [("Local school tax", "local_education_tax"), ("State education tax", "state_education_tax"),
                ("Municipal and county taxes", "other_local_tax"), ("Assessed valuation", "assessed_valuation_with_utilities"),
                ("Equalized valuation", "equalized_valuation_with_utilities")]
EQUALIZED_RATES = [("Local school rate on equalized value", "equalized_rate_local_education"),
                   ("State education rate on equalized value", "equalized_rate_state_education"),
                   ("Total rate on equalized value", "equalized_rate_total")]
EQUALIZED_SCHOOL_RATE = EQUALIZED_RATES[0][0]
TAX_TOWNS_SHOWN = 10  # statewide: the towns with the highest and the lowest full value rates
MAX_TAX_TOWNS = 10  # a comparison's towns, each its own column in the by-year datasets


def _tax_year(row) -> str:
    """A tax year as its label: "2025" (charted as a year)"""
    return str(row.tax_year)


def _dra(row, field: str) -> Optional[float]:
    return getattr(row.dra, field) if row.dra else None


def _doe(row, field: str) -> Optional[float]:
    return getattr(row.doe, field) if row.doe else None


def _to_cooperative(row) -> Optional[float]:
    """The part of a town's local school tax the DOE shows going to a cooperative"""
    return _dollars(sum(s.local_education_tax for s in row.doe.cooperative_shares)) if row.doe and row.doe.cooperative_shares else None


def _latest_tax_year(session: Session) -> Optional[int]:
    """The latest with both publishers' figures: DRA's rates come out months before the DOE's school taxes"""
    return max((y.tax_year for y in property_tax_service.get_years(session) if y.dra_towns and y.doe_towns), default=None)


def _tax_towns(session: Session) -> list:
    """Every town in each tax year with the DOE's figures. A year with only DRA's rates has no equalized rates, and may
    be missing towns."""
    return _once(session, "property_tax_towns", lambda: [t for t in property_tax_service.get_towns(session) if t.doe])


# The rates a median town is figured on, as (column, value)
MEDIAN_RATES = [*((c, lambda t, f=f: _dra(t, f)) for c, f in TAX_RATES), ("Equalization ratio", lambda t: _dra(t, "equalization_ratio")),
                ("Full value rate", lambda t: _dra(t, "full_value_tax_rate")),
                (EQUALIZED_SCHOOL_RATE, lambda t: _doe(t, "equalized_rate_local_education"))]


def _median_of(towns: list, value) -> Optional[float]:
    values = [v for v in map(value, towns) if v is not None]
    return _round(median(values), 2) if values else None


def _tax_ranks(session: Session, year: int) -> dict:
    """Every town's rank in a tax year on DRA's full value rate and on the DOE's local school rate on equalized
    value (highest first), with the number of towns ranked, and the median town's rates"""
    def load():
        towns = property_tax_service.get_towns(session, year=year)
        ranks = {"median": {column: _median_of(towns, value) for column, value in MEDIAN_RATES}}
        for name, value in (("full_value", lambda t: _dra(t, "full_value_tax_rate")),
                            ("school", lambda t: _doe(t, "equalized_rate_local_education"))):
            values = sorted((v for v in map(value, towns) if v is not None), reverse=True)
            ranks[name] = ({t.town_id: values.index(value(t)) + 1 for t in towns if value(t) is not None}, len(values))
        return ranks
    return _once(session, f"property_tax_ranks_{year}", load)


def _rank_dataset(session: Session, rows: list, year: int, title: str) -> dict:
    """Where each town ranks among NH towns in a tax year, beside the median town"""
    ranks = _tax_ranks(session, year)
    (full_value, ranked), (school, school_ranked), middle = ranks["full_value"], ranks["school"], ranks["median"]
    return dataset(
        title, "rate",
        ["Town", "Full value rate", "Rank on the full value rate", EQUALIZED_SCHOOL_RATE, "Rank on the local school rate"],
        [*([t.town_name, _dra(t, "full_value_tax_rate"), full_value.get(t.town_id), _doe(t, "equalized_rate_local_education"),
            school.get(t.town_id)] for t in rows),
         ["Median NH town", middle["Full value rate"], None, middle[EQUALIZED_SCHOOL_RATE], None]],
        None, PROPERTY_TAX_NOTE + f" Rank 1 is the highest of the {ranked} towns with a full value rate and the {school_ranked} with a "
        "local school rate on equalized value; a high rank means high taxes for the value of the property. These are the site's "
        "towns; DRA's own printed ranking also lists unincorporated places, so its ranks can differ.",
        {"Rank on the full value rate": "count", "Rank on the local school rate": "count"},
    )


def _by_town_dataset(rows: list, title: str) -> dict:
    """Towns' rates and school taxes in one tax year, a row each"""
    shares = any(_to_cooperative(t) for t in rows)
    return dataset(
        title, "rate",
        ["Town", *(c for c, _ in TAX_RATES), "School share of the total", "Equalization ratio", "Full value rate",
         EQUALIZED_SCHOOL_RATE, "Local school tax", *(["Part to a cooperative"] if shares else []), "State education tax"],
        [[t.town_name, *(_dra(t, f) for _, f in TAX_RATES), t.school_share_of_total_rate, _dra(t, "equalization_ratio"),
          _dra(t, "full_value_tax_rate"), _doe(t, "equalized_rate_local_education"), _dollars(_doe(t, "local_education_tax")),
          *([_to_cooperative(t)] if shares else []), _dollars(_doe(t, "state_education_tax"))] for t in rows],
        None, PROPERTY_TAX_NOTE + DRA_NOTE + SCHOOL_TAX_NOTE,
        {"School share of the total": "percent", "Equalization ratio": "percent", "Local school tax": "dollars",
         "Part to a cooperative": "dollars", "State education tax": "dollars"},
    )


def _by_year_and_town(rows: list, value, title: str, unit: str, note: str, medians: Optional[dict] = None) -> Optional[dict]:
    """One measure by tax year with a column per town, over the years any town has it, and the median town's
    (by tax year) when it's given"""
    towns = sorted({t.town_name for t in rows})
    found = {(t.tax_year, t.town_name): value(t) for t in rows if value(t) is not None}
    years = sorted({year for year, _ in found})
    if not years:
        return None
    return dataset(title, unit, ["Tax year", *towns, *(["Median NH town"] if medians else [])],
                   [[str(year), *(found.get((year, town)) for town in towns), *([medians.get(year)] if medians else [])] for year in years],
                   None, note + (" The median NH town is the middle town that year." if medians else ""))


def _medians_by_year(session: Session, value) -> dict:
    """{tax year: the median town's value}"""
    by_year = defaultdict(list)
    for t in _tax_towns(session):
        by_year[t.tax_year].append(t)
    return {year: _median_of(towns, value) for year, towns in by_year.items()}


def _property_tax(session: Session, place: dict) -> List[dict]:
    """Property tax rates and school taxes: for a district, each of its towns' DRA rates and DOE school taxes by tax
    year, and where they rank among NH towns; for the state, the totals, the median town and the towns with the
    highest and lowest full value rates. There's no page for these on the site yet, so each dataset carries its
    sources (DRA's for the rates, the DOE's for the school taxes)."""
    year = _latest_tax_year(session)
    if year is None:
        return []
    if place["level"] == "state":
        towns = _tax_towns(session)
        by_year = defaultdict(list)
        for t in towns:
            by_year[t.tax_year].append(t)
        totals = []
        for tax_year, rows in sorted(by_year.items()):
            doe = [t.doe for t in rows if t.doe]
            if not doe:
                continue
            local, state, other = (sum(getattr(d, field) for d in doe) for field in ("local_education_tax", "state_education_tax", "other_local_tax"))
            valuation, without_utilities = sum(d.equalized_valuation_with_utilities for d in doe), sum(d.equalized_valuation for d in doe)
            # As the DOE figures a town's: the state education tax on value without utilities, the others with them
            rates = [1000 * local / valuation, 1000 * state / without_utilities, 1000 * other / valuation]
            totals.append([str(tax_year), _dollars(local), _dollars(state), _dollars(other), _dollars(valuation),
                           *(_round(r, 2) for r in rates[:2]), _round(sum(rates), 2), len(doe)])
        results = [dataset(
            "Property taxes by tax year, statewide", "dollars",
            ["Tax year", "Local school tax", "State education tax", "Municipal and county taxes", "Equalized valuation",
             "Local school rate on equalized value", "State education rate on equalized value", "Total rate on equalized value", "Towns"],
            totals, None, PROPERTY_TAX_NOTE + SCHOOL_TAX_NOTE + " Statewide taxes and valuation are every town's added up; the "
            "statewide rates are those totals per $1,000 of equalized value (derived).",
            {"Local school rate on equalized value": "rate", "State education rate on equalized value": "rate",
             "Total rate on equalized value": "rate", "Towns": "count"}, key="property_tax_state",
        )]
        results[-1]["source"] = DOE_TAX_SOURCE
        medians = []
        for tax_year, rows in sorted(by_year.items()):
            if not any(t.dra for t in rows):
                continue
            medians.append([str(tax_year), *(_median_of(rows, value) for _, value in MEDIAN_RATES)])
        results.append(dataset(
            "The median town's tax rates by tax year", "rate", ["Tax year", *(c for c, _ in MEDIAN_RATES)], medians, None,
            PROPERTY_TAX_NOTE + DRA_NOTE + " Each column is the middle town on that rate alone, so the columns don't add up to the total.",
            {"Equalization ratio": "percent"},
        ))
        results[-1]["source"] = DRA_SOURCE
        latest = [t for t in by_year[year] if _dra(t, "full_value_tax_rate") is not None]
        ranked = sorted(latest, key=lambda t: (-t.dra.full_value_tax_rate, t.town_name))
        shown = ranked[:TAX_TOWNS_SHOWN] + ranked[-TAX_TOWNS_SHOWN:]
        full_value = _tax_ranks(session, year)["full_value"][0]
        results.append(dataset(
            f"Towns with the highest and lowest full value tax rates, tax year {year}", "rate",
            ["Town", "Rank", "Full value rate", "Total", "Equalization ratio", EQUALIZED_SCHOOL_RATE, "School share of the total"],
            [[t.town_name, full_value[t.town_id], t.dra.full_value_tax_rate, t.dra.total_rate, t.dra.equalization_ratio,
              _doe(t, "equalized_rate_local_education"), t.school_share_of_total_rate] for t in shown],
            None, PROPERTY_TAX_NOTE + DRA_NOTE + f" The {TAX_TOWNS_SHOWN} highest and {TAX_TOWNS_SHOWN} lowest of {len(ranked)} towns; "
            "rank 1 is the highest. Unincorporated places and towns with few homes can have unusually low rates.",
            {"Rank": "count", "Equalization ratio": "percent", "School share of the total": "percent"},
        ))
        results[-1]["source"] = DRA_SOURCE
        return results
    rows = property_tax_service.get_towns(session, district_id=place["id"])
    if not rows:
        return []
    towns = sorted({t.town_name for t in rows})
    latest = sorted((t for t in rows if t.tax_year == year), key=lambda t: t.town_name)
    where = ", ".join(towns)
    if len(towns) == 1:
        dra = [t for t in rows if t.dra]
        results = [dataset(
            f"Property tax rates by tax year, {where}", "rate",
            ["Tax year", *(c for c, _ in TAX_RATES), "School share of the total", "Equalization ratio", "Full value rate", "Date set"],
            [[_tax_year(t), *(getattr(t.dra, f) for _, f in TAX_RATES), t.school_share_of_total_rate, t.dra.equalization_ratio,
              t.dra.full_value_tax_rate, t.dra.date_rate_set.isoformat()] for t in dra],
            None, PROPERTY_TAX_NOTE + DRA_NOTE, {"School share of the total": "percent", "Equalization ratio": "percent"},
            key="property_tax",
        )]
        results[-1]["source"] = DRA_SOURCE
        doe = [t for t in rows if t.doe]
        shares = any(_to_cooperative(t) for t in doe)
        cooperatives = sorted({s.district_name for t in doe for s in t.doe.cooperative_shares})
        results.append(dataset(
            f"School taxes by tax year, {where}", "dollars",
            ["Tax year", *(c for c, _ in SCHOOL_TAXES[:1]), *(["Part to a cooperative"] if shares else []), *(c for c, _ in SCHOOL_TAXES[1:]),
             *(c for c, _ in EQUALIZED_RATES)],
            [[_tax_year(t), _dollars(t.doe.local_education_tax), *([_to_cooperative(t)] if shares else []),
              *(_dollars(getattr(t.doe, f)) for _, f in SCHOOL_TAXES[1:]), *(getattr(t.doe, f) for _, f in EQUALIZED_RATES)] for t in doe],
            None, PROPERTY_TAX_NOTE + SCHOOL_TAX_NOTE + (f" The part to a cooperative goes to {', '.join(cooperatives)}." if cooperatives else ""),
            {c: "rate" for c, _ in EQUALIZED_RATES},
        ))
        results[-1]["source"] = DOE_TAX_SOURCE
    else:
        results = [_by_town_dataset(latest, f"Property tax rates and school taxes by town, tax year {year}, {place['name']}")]
        results[-1]["source"] = DRA_SOURCE
        for value, title, unit, note, source in (
                (lambda t: _dra(t, "total_rate"), "Total tax rate", "rate", DRA_NOTE, DRA_SOURCE),
                (lambda t: _dra(t, "full_value_tax_rate"), "Full value tax rate", "rate", DRA_NOTE, DRA_SOURCE),
                (lambda t: _doe(t, "equalized_rate_local_education"), EQUALIZED_SCHOOL_RATE.capitalize(), "rate", SCHOOL_TAX_NOTE, DOE_TAX_SOURCE),
                (lambda t: _dollars(_doe(t, "local_education_tax")), "Local school tax", "dollars", SCHOOL_TAX_NOTE, DOE_TAX_SOURCE),
                # A cooperative its towns' own districts also tax for (Souhegan): the part the DOE shows going to it
                (lambda t: _dollars(sum(s.local_education_tax for s in t.doe.cooperative_shares if s.district_id == place["id"]))
                 if t.doe and any(s.district_id == place["id"] for s in t.doe.cooperative_shares) else None,
                 "Local school tax to the cooperative", "dollars",
                 SCHOOL_TAX_NOTE + f" This is the part of each town's local school tax the DOE shows going to {place['name']}; the "
                 "rest pays the town's own school district.", DOE_TAX_SOURCE)):
            found = _by_year_and_town(rows, value, f"{title} by tax year and town, {place['name']}", unit, PROPERTY_TAX_NOTE + note)
            if found:
                found["source"] = source
                results.append(found)
    if latest:
        results.append(_rank_dataset(session, latest, year, f"Where {where} {'ranks' if len(towns) == 1 else 'rank'} among NH towns, tax year {year}"))
        results[-1]["source"] = DRA_SOURCE
    return results


def _compare_property_tax(session: Session, places: List[dict]) -> dict:
    """Several districts' towns (and the median town for the state) side by side: the latest tax year's rates and
    school taxes, a row per town, and the rates on market value by year with a column per town"""
    year = _latest_tax_year(session)
    if year is None:
        raise DataToolError("The site has no property tax rates yet.")
    rows, names, state = [], [], False
    for place in places:
        if place["level"] == "state":
            state = True
            names.append("New Hampshire")
            continue
        found = property_tax_service.get_towns(session, district_id=place["id"])
        if not found:
            raise DataToolError(f"The site has no property tax rates for {place['name']}.")
        names.append(place["name"])
        seen = {r.town_id for r in rows}
        rows += [t for t in found if t.town_id not in seen]
    latest = sorted((t for t in rows if t.tax_year == year), key=lambda t: t.town_name)
    results = [_by_town_dataset(latest, f"Property tax rates and school taxes, tax year {year}: {', '.join(names)}")]
    if state:
        middle = _tax_ranks(session, year)["median"]
        results[0]["rows"].append([middle.get(column) if column != "Town" else "Median NH town" for column in results[0]["columns"]])
        results[0]["note"] += (" The median NH town is the middle town on each rate alone, so its rates don't add up to its total; "
                               "it has no tax dollars.")
    results[0]["source"] = DRA_SOURCE
    if len({t.town_name for t in rows}) <= MAX_TAX_TOWNS:
        for value, title, note, source in (
                (lambda t: _dra(t, "full_value_tax_rate"), "Full value tax rate", DRA_NOTE, DRA_SOURCE),
                (lambda t: _doe(t, "equalized_rate_local_education"), EQUALIZED_SCHOOL_RATE.capitalize(), SCHOOL_TAX_NOTE, DOE_TAX_SOURCE)):
            found = _by_year_and_town(rows, value, f"{title} by tax year: {', '.join(names)}", "rate", PROPERTY_TAX_NOTE + note,
                                      _medians_by_year(session, value) if state else None)
            if found:
                found["source"] = source
                results.append(found)
    else:
        results[0]["note"] += f" These places have more than {MAX_TAX_TOWNS} towns, so only the latest year is side by side."
    return {"places": names, "datasets": results}


# -------------------- Ranking districts --------------------

ORDERS = ("highest", "lowest")
# Measures districts can be ranked on: label, unit, topic (for the page) and how to read them
RANK_MEASURES = {
    "cost_per_student": ("Cost per student", "dollars", "spending"),
    "teacher_salary": ("Average teacher salary", "dollars", "staff"),
    "graduation_rate": ("Four-year graduation rate", "percent", "graduation"),
    "math_proficiency": ("Percent proficient in math", "percent", "test_scores"),
    "reading_proficiency": ("Percent proficient in reading", "percent", "test_scores"),
    "science_proficiency": ("Percent proficient in science", "percent", "test_scores"),
    "students": ("Students enrolled", "count", "enrollment"),
    "question_two_yes_share": ("Question 2 yes share", "percent", "question_two"),
}
# Graduation rates for classes smaller than this swing too much from year to year to rank
MIN_CLASS_SIZE = 20


def rank_districts(session: Session, measure: str, order: str = "highest") -> dict:
    """Every public district's latest value of one measure, sorted, with each district's page."""
    if measure not in RANK_MEASURES:
        raise DataToolError(f"Unknown measure {measure}; use one of {', '.join(RANK_MEASURES)}.")
    if order not in ORDERS:
        raise DataToolError("Order is highest or lowest.")
    label, unit, topic = RANK_MEASURES[measure]
    names = {d.id: d.name for d in location_service.get_districts(session, is_public=True)}
    values: Dict[int, Dict[int, float]] = defaultdict(dict)  # year -> district -> value
    note = None
    if measure == "cost_per_student":
        for row in finance_service.get_district_per_pupil_costs(session):
            district = _field(row, "district_id_fk") or _field(row, "district_id")
            if _field(row, "total") is not None:
                values[_field(row, "year")][district] = _field(row, "total")
        note = "The state's cost per pupil: operating spending less tuition and transportation, per student. Very small districts can have unusual figures."
    elif measure == "teacher_salary":
        for row in staff_service.get_district_teacher_average_salary(session):
            if row.get("salary"):
                values[row["year"]][row["district_id"]] = round(row["salary"])
    elif measure == "graduation_rate":
        for row in outcome_service.get_district_graduation_cohort(session):
            if row["cohort_size"] and row["cohort_size"] >= MIN_CLASS_SIZE:
                values[row["year"]][row["district_id"]] = _round(100 * row["graduate"] / row["cohort_size"])
        note = f"Districts with a high school whose class had at least {MIN_CLASS_SIZE} students. Years are graduating classes."
    elif measure.endswith("_proficiency"):
        subject = {"math": 1, "reading": 2, "science": 3}[measure.split("_")[0]]
        for row in assessment_service.get_district_assessments(session, assessment_subgroup_id=ALL_STUDENTS, assessment_subject_id=subject, grade_id=999):
            if row["above_proficient_percentage"] is not None:
                values[row["year"]][row["district_id"]] = _round(row["above_proficient_percentage"], 0)
        note = "All tested grades. Districts the state reports only as under 10% or over 90% are left out."
    elif measure == "question_two_yes_share":
        unofficial = set()
        for row in question_two_service.get_district_results(session):
            values[row.year][row.district_id] = row.yes_percentage
            if not row.is_official:
                unofficial.add(row.year)
        note = QUESTION_TWO_NOTE + (UNOFFICIAL_NOTE if unofficial and max(unofficial) == max(values) else "")
    else:
        for row in safety_service.get_district_safety_enrollment(session):
            if row["total_enrollment"]:
                values[row["year"]][row["district_id"]] = row["total_enrollment"]
        note = "Students enrolled in the district's schools, from the state's school safety reports."
    latest = max((year for year, by_district in values.items() if any(d in names for d in by_district)), default=None)
    if latest is None:
        return {"datasets": [], "districts": []}
    highest = order != "lowest"
    ranked = sorted(((names[d], v, d) for d, v in values[latest].items() if d in names), key=lambda item: item[1], reverse=highest)
    year_text = {"graduation_rate": f"class of {latest}", "question_two_yes_share": f"{latest} election"}.get(measure, school_year(latest))
    section = DISTRICT_SECTIONS.get(topic)
    ranking = dataset(
        f"{label} by district, {year_text}, {'highest' if highest else 'lowest'} first", unit,
        ["District", label], [[name, value] for name, value, _ in ranked],
        STATE_PAGES.get(topic), note,
    )
    if topic == "question_two":
        ranking["source"] = _question_two_source(latest)
    return {
        "datasets": [ranking],
        # Each district's page on this measure, for links; Question 2 has no page yet
        "districts": [{"name": name, "page": f"/district/{district}/{section}"} for name, _, district in ranked] if section else [],
    }


# -------------------- Ranking schools --------------------

SCHOOL_RANK_MEASURES = {
    "math_proficiency": ("Percent proficient in math", "percent", "test_scores"),
    "reading_proficiency": ("Percent proficient in reading", "percent", "test_scores"),
    "science_proficiency": ("Percent proficient in science", "percent", "test_scores"),
    "graduation_rate": ("Four-year graduation rate", "percent", "graduation"),
    "students": ("Students enrolled", "count", "enrollment"),
}
# Schools by the grades they teach (grade ids: 2 is kindergarten, 3 to 14 grades 1 to 12); K-8
# schools are elementary schools
SCHOOL_LEVELS = {
    "elementary": ("elementary schools", lambda low, high: low <= 4 and 5 <= high <= 10),
    "middle": ("middle schools", lambda low, high: 7 <= low <= 9 and 10 <= high <= 11),
    "high": ("high schools", lambda low, high: high >= 14),
    "all": ("all schools", lambda low, high: True),
}
SCHOOL_LEVEL_NOTE = ("Elementary schools start by grade 2 and end between grades 3 and 8 (so K-8 schools count); middle schools "
                     "start at grade 5, 6 or 7 and end at grade 8 or 9; high schools teach grade 12.")
# Schools with fewer students tested than this (the state's lower bound) swing too much to rank
MIN_TESTED = 20
# Where the state reports only a range, as the site shows it; ranked as just inside the range
BOUNDS = {"SCORE_UNDER_10": ("<10%", 9.5), "SCORE_OVER_90": (">90%", 90.5)}


def rank_schools(session: Session, measure: str, order: str = "highest", level: str = "all", district_id: Optional[int] = None) -> dict:
    """Current public schools' latest value of one measure, sorted, with each school's page; all
    schools of one level (public charter schools too, as the site's ranks count them), or a district's."""
    if measure not in SCHOOL_RANK_MEASURES:
        raise DataToolError(f"Unknown measure {measure}; use one of {', '.join(SCHOOL_RANK_MEASURES)}.")
    if level not in SCHOOL_LEVELS:
        raise DataToolError(f"Unknown level {level}; use one of {', '.join(SCHOOL_LEVELS)}.")
    if order not in ORDERS:
        raise DataToolError("Order is highest or lowest.")
    label, unit, topic = SCHOOL_RANK_MEASURES[measure]
    level_name, in_level = SCHOOL_LEVELS[level]
    district = _place(session, "district", district_id) if district_id is not None else None
    districts = {d.id: d.name for d in location_service.get_districts(session, is_public=True)}
    schools = {}
    for school in location_service.get_schools(session, district_id=district["id"] if district else None):
        grades = sorted(g.id for g in (school.grades or []))
        if (_field(school, "district_id_fk") in districts or school.kind == "charter") and grades and in_level(grades[0], grades[-1]):
            schools[school.id] = school
    values: Dict[int, Dict[int, tuple]] = defaultdict(dict)  # year -> school -> (shown, sort value)
    notes = [SCHOOL_LEVEL_NOTE]
    if measure.endswith("_proficiency"):
        subject = {"math": 1, "reading": 2, "science": 3}[measure.split("_")[0]]
        for row in assessment_service.get_school_assessments(session, district_id=district["id"] if district else None,
                                                             assessment_subgroup_id=ALL_STUDENTS, assessment_subject_id=subject, grade_id=999):
            if row["school_id"] not in schools or (row.get("total_fay_students_low") or 0) < MIN_TESTED:
                continue
            exception = getattr(row.get("above_proficient_percentage_exception"), "name", row.get("above_proficient_percentage_exception"))
            if row["above_proficient_percentage"] is not None:
                value = _round(row["above_proficient_percentage"], 0)
                values[row["year"]][row["school_id"]] = (value, value)
            elif exception in BOUNDS:
                values[row["year"]][row["school_id"]] = BOUNDS[exception]
        notes.append(f"All tested grades. Schools with fewer than {MIN_TESTED} students tested are left out; where the state reports only "
                     "under 10% or over 90%, that's shown and ranked just inside it.")
    elif measure == "graduation_rate":
        for row in outcome_service.get_school_graduation_cohort(session, district_id=district["id"] if district else None):
            if row["school_id"] in schools and row["cohort_size"] and row["cohort_size"] >= MIN_CLASS_SIZE:
                value = _round(100 * row["graduate"] / row["cohort_size"])
                values[row["year"]][row["school_id"]] = (value, value)
        notes.append(f"High schools whose class had at least {MIN_CLASS_SIZE} students. Years are graduating classes.")
    else:
        for row in enrollment_service.get_school_enrollment_totals(session):
            if row["school_id"] in schools and row["enrollment"]:
                values[row["year"]][row["school_id"]] = (row["enrollment"], row["enrollment"])
        notes.append("Students at each school on October 1, all grades.")
    latest = max((year for year, by_school in values.items() if by_school), default=None)
    if latest is None:
        return {"datasets": [], "schools": []}
    highest = order != "lowest"
    ranked = sorted(values[latest].items(), key=lambda item: (-item[1][1] if highest else item[1][1], schools[item[0]].name))
    year_text = f"class of {latest}" if measure == "graduation_rate" else school_year(latest)
    where = f" in {district['name']}" if district else ""
    section = SCHOOL_SECTIONS[topic]
    if any(schools[i].kind == "charter" for i in values[latest]):
        notes.append("Public charter schools are included; they belong to no district.")
    return {
        "datasets": [dataset(
            f"{label} by school, {level_name}{where}, {year_text}, {'highest' if highest else 'lowest'} first", unit,
            ["School", "District", "Grades", label],
            [[schools[i].name.strip(), districts.get(_field(schools[i], "district_id_fk"), "Charter school"), _grade_span(schools[i]), shown]
             for i, (shown, _) in ranked],
            page_for(district, topic) if district else STATE_PAGES[topic], " ".join(notes),
        )],
        # Each school's page on this measure, for links
        "schools": [{"name": schools[i].name.strip(), "page": f"/school/{i}/{section}"} for i, _ in ranked],
    }


# -------------------- Comparing places --------------------

# What compare_places lines up for each topic: (dataset key, column, label)
COMPARE_MEASURES = {
    "enrollment": [("students", 1, "Students"), ("low_income", "Share of students", "Low-income share"), ("english_learners", "Share of students", "English learner share"),
                   ("disabilities", "Share of students", "Students with disabilities share")],
    "test_scores": [("proficiency", "Math", "Percent proficient in math"), ("proficiency", "Reading", "Percent proficient in reading"), ("proficiency", "Science", "Percent proficient in science")],
    "graduation": [("cohorts", "Graduated", "Four-year graduation rate"), ("cohorts", "Dropped out", "Dropped out"), ("plans", "Four-Year College", "Planning a four-year college")],
    "spending": [("cost", "All grades", "Cost per student"), ("revenue", "Local share", "Share of revenue from local sources"),
                 ("categories", "Special education share", "Special education share of spending")],
    "balance_sheet": [("fund_balance", "Unassigned fund balance", "Unassigned fund balance"), ("fund_balance", "Total fund balance", "Total fund balance")],
    "staff": [("salary", "Average salary", "Average teacher salary"), ("schedule", "Starting, bachelor's", "Starting teacher salary (bachelor's)"),
              ("class_size", "Grades 3-4", "Average class size, grades 3-4"), ("degrees", "Share with a master's or more", "Teachers with a master's or more")],
    "safety": [("truancy", "Share of students", "Share of students truant"), ("bullying", "Reports per 1,000 students", "Bullying reports per 1,000 students"),
               ("restraint", "Restraints per 1,000 students", "Restraints per 1,000 students"), ("incidents", "All serious incidents", "Serious safety incidents")],
    "efa": [("efa_students", "EFA students", "EFA students"), ("efa_students", "Share of public school students", "EFA students as a share of public school students")],
    "question_two": [("question_two", "Yes share", "Question 2 yes share"), ("question_two", "Adopted the school tax cap", "Adopted the school tax cap")],
    "adequacy_aid": [("adequacy_totals", "Adequacy grant", "Adequacy grant"), ("adequacy_totals", "Total state aid", "Total state aid (grant plus SWEPT)")],
    "special_education_aid": [("special_education_aid", "Aid paid", "Special education aid paid"),
                              ("special_education_aid", "Total cost", "Costs of high-cost special education students")],
    "child_care": [("child_care_totals", "Licensed places", "Licensed child care places"), ("child_care_totals", "Infant places", "Infant places"),
                   ("child_care_totals", "Toddler places", "Toddler places"), ("child_care_totals", "Programs", "Child care programs")],
}
# Topics compared their own way: by measure (census), or by town (property_tax)
COMPARE_TOPICS = [*COMPARE_MEASURES, "census", "property_tax"]
MAX_COMPARE = 5


def compare_places(session: Session, topic: str, places: List[dict]) -> dict:
    """The same measures for several places side by side: each measure by year with a column per
    place, and the latest year shared by all as one table with a row per place."""
    if topic not in COMPARE_TOPICS:
        raise DataToolError(f"Comparisons cover {', '.join(COMPARE_TOPICS)}; for {topic}, call get_data for each place.")
    if not 2 <= len(places) <= MAX_COMPARE:
        raise DataToolError(f"Compare 2 to {MAX_COMPARE} places.")
    if topic in ("census", "property_tax"):
        found = [_place(session, item.get("level"), item.get("id")) for item in places]
        if any(place["level"] == "school" for place in found):
            what = "Census estimates are" if topic == "census" else "Property taxes are"
            raise DataToolError(f"{what} for districts and the state, not individual schools; compare their districts.")
        return _compare_census(session, found) if topic == "census" else _compare_property_tax(session, found)
    found = []
    for item in places:
        place = _place(session, item.get("level"), item.get("id"))
        if place.get("kind") == "charter" and topic in CHARTER_TOPICS:
            place = _charter_board(place)
        if place["level"] == "school" and topic not in SCHOOL_SECTIONS:
            raise DataToolError(f"{topic} isn't reported for individual schools; compare their districts.")
        name = "New Hampshire" if place["level"] == "state" else place["name"]
        found.append((name, {d["key"]: d for d in TOPIC_FUNCTIONS[topic](session, place) if d.get("key")}))
    names = [name for name, _ in found]
    results = []
    latest_rows: Dict[str, dict] = defaultdict(dict)
    latest_units: Dict[str, str] = {}
    for key, column, label in COMPARE_MEASURES[topic]:
        by_label: Dict[str, dict] = defaultdict(dict)
        unit, first_column, source, state_test = None, None, None, False
        for name, datasets in found:
            data = datasets.get(key)
            if not data:
                continue
            index = column if isinstance(column, int) else data["columns"].index(column) if column in data["columns"] else None
            if index is None:
                continue
            unit = unit or data["units"][data["columns"][index]]
            first_column = first_column or data["columns"][0]
            # Data with no site page (Question 2) names its outside source instead
            source = source or data.get("source")
            state_test = state_test or data.get("state_test", False)
            for row in data["rows"]:
                by_label[row[0]][name] = row[index]
        if not by_label:
            continue
        labels = sorted(by_label)
        present = [name for name in names if any(name in values for values in by_label.values())]
        results.append(dataset(
            f"{label} by year: {', '.join(present)}", unit, [first_column, *present],
            [[x, *(by_label[x].get(name) for name in present)] for x in labels], STATE_PAGES.get(topic), state_test=state_test,
        ))
        if source:
            results[-1]["source"] = source
        shared = [x for x in labels if all(by_label[x].get(name) is not None for name in present)]
        if shared:
            heading = f"{label} ({shared[-1]})"
            latest_units[heading] = unit
            for name in present:
                latest_rows[name][heading] = by_label[shared[-1]][name]
    if latest_rows:
        columns = list(latest_units)
        results.append(dataset(
            f"Latest comparison: {', '.join(names)}", "number", ["Place", *columns],
            [[name, *(latest_rows[name].get(heading) for heading in columns)] for name in names if name in latest_rows],
            STATE_PAGES.get(topic), "Each measure's latest year that every place has, shown in its column heading.", latest_units,
        ))
        if any(item.get("source") for item in results):
            results[-1]["source"] = next(item["source"] for item in results if item.get("source"))
    return {"places": names, "datasets": results}


TOPIC_FUNCTIONS: Dict[str, Callable[[Session, dict], List[dict]]] = {
    "enrollment": _enrollment,
    "test_scores": _test_scores,
    "graduation": _graduation,
    "spending": _spending,
    "balance_sheet": _balance_sheet,
    "staff": _staff,
    "safety": _safety,
    "efa": _efa,
    "question_two": _question_two,
    "child_care": _child_care,
    "census": _census,
    "adequacy_aid": _adequacy_aid,
    "special_education_aid": _special_education_aid,
    "property_tax": _property_tax,
}


# What a new school's first figures in each topic will be, for saying why there are none yet
FIRST_FIGURES = {
    "enrollment": "enrollment", "test_scores": "test results", "graduation": "graduation figures", "safety": "safety figures",
}


def _not_yet_message(place: dict, topic: str) -> str:
    """Why a school that opened recently has no figures in a topic: it opened after the latest ones."""
    when = (f"{place['name']} opened on {place['opened']}" if place.get("kind") == "charter"
            else f"The state's record of {place['name']} starts on {place['opened']} (when it opened, or was reorganized or renumbered)")
    return (f"{when}, after the latest {FIRST_FIGURES[topic]} the state has published, so there are none for it yet; "
            "they'll come with the state's next reports.")


def get_data(session: Session, topic: str, level: str, place_id: Optional[int] = None) -> dict:
    """The datasets for one topic at one place, with the place's name."""
    if topic not in TOPIC_FUNCTIONS:
        raise DataToolError(f"Unknown topic {topic}; use one of {', '.join(TOPICS)}.")
    if level not in LEVELS:
        raise DataToolError(f"Unknown level {level}; use state, district or school.")
    place = _place(session, level, place_id)
    if level == "school" and topic in (place.get("not_yet_reported") or []):
        raise DataToolError(_not_yet_message(place, topic))
    if place.get("kind") == "charter" and topic in CHARTER_TOPICS:
        place = _charter_board(place)
    elif level == "school" and topic not in SCHOOL_SECTIONS:
        if place.get("kind") == "charter":
            raise DataToolError(f"{topic} isn't on this site for charter schools: {place['name']} is a {CHARTER_SCHOOL}, so no district's figures cover it.")
        raise DataToolError(f"{topic} isn't reported for individual schools; ask for the school's district (district id {place.get('district_id')}).")
    datasets = TOPIC_FUNCTIONS[topic](session, place)
    return {"place": place["name"], "datasets": datasets}
