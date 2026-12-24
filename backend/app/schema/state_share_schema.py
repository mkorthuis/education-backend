from typing import List, Optional

from pydantic import BaseModel


class StateShareNationalGet(BaseModel):
    """A state's (or the U.S.'s) public school revenue by source in a fiscal year, as percentages of its total,
    from the Census Bureau's Annual Survey of School System Finances"""
    year: int
    code: str
    name: str
    kind: str  # state or nation
    state_share: float
    federal_share: float
    local_share: float


class StateShareBaselineGet(BaseModel):
    """New Hampshire's school revenue in the model's year, by the Census Bureau's definitions: the statewide
    education property tax (SWEPT) counts as state money, and payments between districts aren't counted.
    Dollars; each part's year is given where it isn't the model's own."""
    fiscal_year: int  # 2026 = 2025-26
    school_year: str
    tax_year: int  # the property tax year that pays for it (set in the fall of 2025)
    swept: float  # the SWEPT raised for the year, every town
    swept_rate: float  # per $1,000 of equalized value, not counting utility property
    swept_base_tax_year: int  # the equalized values the SWEPT is levied on
    swept_base: float
    adequacy_grant: float  # paid from the education trust fund, after SWEPT
    other_state_aid: float  # building, special education, career and technical education and other state aid
    other_state_aid_year: int
    federal: float  # without pandemic relief (ESSER), which has ended
    federal_year: int
    federal_relief_left_out: float
    local_education_tax: float  # every town's local school property tax
    local_other: float  # meal sales, investment earnings, fees and other local revenue (not tuition between districts)
    local_other_year: int
    total: float
    state_share: float  # percent
    # The state's median gross rent a month (Census ACS 5-year), for towns too small to have their own
    median_gross_rent: Optional[float] = None
    acs_release: Optional[str] = None


class StateShareTownGet(BaseModel):
    """A town's school taxes and state aid in the model's year, with the Census figures used for a typical
    household. Dollars unless noted; rates are per $1,000 of assessed value, as on a tax bill."""
    town_id: int
    name: str
    # The town a part belongs to, where the DOE reports the part on its own (Penacook, in Concord): its money
    # counts in the state's totals, but it isn't a town to choose or count
    part_of: Optional[str] = None
    districts: List[str]
    resident_students: Optional[float] = None  # average daily membership of the town's resident students
    cost_adequate_education: Optional[float] = None  # the adequacy formula's cost: base plus extra student rates
    formula_aid: Optional[float] = None  # that cost plus extraordinary need and fiscal capacity aid, before SWEPT
    hold_harmless: Optional[float] = None
    swept: float
    adequacy_grant: Optional[float] = None
    final_total_state_grant: Optional[float] = None  # SWEPT plus the adequacy grant
    swept_base: float  # the equalized value the SWEPT is levied on, not counting utilities
    local_education_tax: float
    assessed_valuation: float
    assessed_valuation_with_utilities: float
    equalized_valuation: float
    equalized_valuation_with_utilities: float
    municipal_rate: Optional[float] = None
    county_rate: Optional[float] = None
    local_education_rate: Optional[float] = None
    state_education_rate: Optional[float] = None
    total_rate: Optional[float] = None
    equalization_ratio: Optional[float] = None  # percent
    population: Optional[float] = None
    households: Optional[float] = None
    per_capita_income: Optional[float] = None
    median_household_income: Optional[float] = None
    median_home_value: Optional[float] = None
    owner_occupied_pct: Optional[float] = None
    seasonal_pct: Optional[float] = None  # share of housing units for seasonal use
    median_gross_rent: Optional[float] = None
    # Households by income (Census table B19001): under $10,000, $10,000-14,999, ... $150,000-199,999, $200,000 or more
    income_brackets: Optional[List[float]] = None
    acs_release: Optional[str] = None  # e.g. 2020-2024


class StateShareRevenueSourceGet(BaseModel):
    """One of New Hampshire's General Fund and Education Trust Fund revenue sources: a fiscal year's revenue and
    the rate it's collected at"""
    code: str
    name: str
    fiscal_year: int
    status: str  # actual, unaudited, budget or estimate
    general_fund: Optional[float] = None
    education_trust_fund: Optional[float] = None
    total: float
    rate_base_total: Optional[float] = None  # what the rate raised before others' shares, where that differs
    kind: str  # rate (set by a tax rate), volume (sales or profits, not a rate), or fixed
    rate: Optional[float] = None
    rate_unit: Optional[str] = None
    rate_text: Optional[str] = None
    base_text: Optional[str] = None
    citation: Optional[str] = None
    state_share_of_increase: Optional[float] = None  # percent of an increase the state keeps, where the law shares it
    source_url: Optional[str] = None  # the law
    revenue_source_url: Optional[str] = None  # the report the revenue was read from
    note: Optional[str] = None


class StateShareModelGet(BaseModel):
    baseline: StateShareBaselineGet
    national: List[StateShareNationalGet]
    towns: List[StateShareTownGet]
    revenue_sources: List[StateShareRevenueSourceGet]
