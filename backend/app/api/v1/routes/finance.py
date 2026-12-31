from fastapi import APIRouter, Query
from typing import List, Optional

from app.api.v1.deps import SessionDep
from app.schema.finance_schema import (
    FinancialReportGet, AllEntryTypesGet, AllFundTypesGet,
    StateCostPerPupilGet, DistrictCostPerPupilGet,
    ExpenditureStateRollupGet, RevenueStateTotalGet, ExpenditureStateTotalGet,
    DOEFormADMStateGet, PrivateSchool990Get, PrivateSchoolTuitionGet,
    FormCostPerPupilGet, StateFormCostPerPupilGet, DistrictRevenueSourcesGet, StateRevenueSourcesGet,
    SpendingNoteGet, StateTuitionPaidGet, TuitionPaidGet
)
from app.service.public.finance_service import finance_service
from app.service.public.school_funding_service import school_funding_service
from app.core.cache import cache_response

router = APIRouter()

@router.get("/report", 
    response_model=List[FinancialReportGet],
    summary="Get financial report",
    description="Retrieves a comprehensive financial report for a specific district and year, including DOE form data and all related financial data.",
    response_description="Financial report with DOE form and related financial data")
@cache_response("finance_report")
def get_financial_report(
    session: SessionDep,
    district_id: int = Query(..., description="District ID"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    """
    Get a comprehensive financial report for a specific district and year.
    
    This includes:
    - DOE Form data
    - Balance sheets
    - Revenues
    - Expenditures
    
    All related data is included with appropriate details.
    """
    return finance_service.get_financial_report(
        session=session,
        district_id=district_id,
        year=year
    )

@router.get("/entry-types",
    response_model=AllEntryTypesGet,
    summary="Get all entry types",
    description="Retrieves all entry types (balance, revenue, expenditure) with their categories and super categories.",
    response_description="All entry types with categories and super categories")
@cache_response("finance_entry_types")
def get_all_entry_types(
    session: SessionDep
):
    """
    Get all entry types (balance, revenue, expenditure) with their categories and super categories.
    
    This includes:
    - Balance entry types with their categories and super categories
    - Revenue entry types with their categories and super categories
    - Expenditure entry types with their categories and super categories
    """
    return finance_service.get_all_entry_types(session=session)

@router.get("/fund-types",
    response_model=AllFundTypesGet,
    summary="Get all fund types",
    description="Retrieves all fund types (balance, revenue, expenditure).",
    response_description="All fund types")
@cache_response("finance_fund_types")
def get_all_fund_types(
    session: SessionDep
):
    """
    Get all fund types (balance, revenue, expenditure).
    
    This includes:
    - Balance fund types
    - Revenue fund types
    - Expenditure fund types
    """
    return finance_service.get_all_fund_types(session=session)

@router.get("/per-pupil/state",
    response_model=List[StateCostPerPupilGet],
    summary="Get state level per pupil costs",
    description="Retrieves state level per pupil costs, optionally filtered by year.",
    response_description="State level per pupil costs")
@cache_response("finance_per_pupil_state")
def get_state_per_pupil_costs(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    """
    Get state level per pupil costs, optionally filtered by year.
    
    If year is not provided, returns data for all available years.
    """
    return finance_service.get_state_per_pupil_costs(
        session=session,
        year=year
    )

@router.get("/per-pupil/district",
    response_model=List[DistrictCostPerPupilGet],
    summary="Get district level per pupil costs",
    description="Retrieves district level per pupil costs, optionally filtered by district ID and year.",
    response_description="District level per pupil costs")
@cache_response("finance_per_pupil_district")
def get_district_per_pupil_costs(
    session: SessionDep,
    district_id: Optional[int] = Query(None, description="Optional district ID to filter by"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    """
    Get district level per pupil costs, optionally filtered by district ID and year.
    
    If district_id is not provided, returns data for all districts.
    If year is not provided, returns data for all available years.
    """
    return finance_service.get_district_per_pupil_costs(
        session=session,
        district_id=district_id,
        year=year
    )

@router.get("/per-pupil/form/state",
    response_model=List[StateFormCostPerPupilGet],
    summary="Get state level per pupil costs from districts' forms",
    description="Every school district's cost per pupil together, weighted by average daily membership, from the DOE-25 forms that are in for years the state hasn't published yet. Lists the districts whose forms aren't.")
@cache_response("finance_per_pupil_form_state")
def get_state_form_costs(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_state_form_costs(session=session, year=year)

@router.get("/per-pupil/form/district",
    response_model=List[FormCostPerPupilGet],
    summary="Get district level per pupil costs from districts' forms",
    description="The cost per pupil a district's own DOE-25 form works out, for years the state hasn't published yet, with the average daily membership it's divided by. Use /per-pupil/district for the state's figures.")
@cache_response("finance_per_pupil_form_district")
def get_district_form_costs(
    session: SessionDep,
    district_id: Optional[int] = Query(None, description="Optional district ID to filter by"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_district_form_costs(session=session, district_id=district_id, year=year)

@router.get("/spending-notes",
    response_model=List[SpendingNoteGet],
    summary="Get notes about districts' spending",
    description="What a district's DOE-25 form can't say about its spending, written by hand with its source: a sentence to show with a year's report (kind note), or where the students it pays tuition for go (kind tuition).")
@cache_response("finance_spending_notes")
def get_spending_notes(
    session: SessionDep,
    district_id: Optional[int] = Query(None, description="Optional district ID to filter by"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_spending_notes(session=session, district_id=district_id, year=year)

@router.get("/tuition-paid/state",
    response_model=List[StateTuitionPaidGet],
    summary="Get the tuition all districts pay for students at other schools",
    description="What districts' DOE-25 forms say they paid other districts and schools for their students, by program, from FY2016 on. It's all in their expenditure lines too, under the program's instruction.")
@cache_response("finance_tuition_paid_state")
def get_state_tuition_paid(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_state_tuition_paid(session=session, year=year)

@router.get("/tuition-paid/district",
    response_model=List[TuitionPaidGet],
    summary="Get the tuition a district pays for students at other schools",
    description="What a district's DOE-25 forms say it paid other districts and schools for its students, by program, from FY2016 on. It's all in the district's expenditure lines too, under the program's instruction.")
@cache_response("finance_tuition_paid_district")
def get_district_tuition_paid(
    session: SessionDep,
    district_id: int = Query(description="The district's ID"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_district_tuition_paid(session=session, district_id=district_id, year=year)

@router.get("/revenue-sources/state",
    response_model=List[StateRevenueSourcesGet],
    summary="Get where school districts' money comes from, statewide",
    description="All school districts' revenue by source (property tax with SWEPT, state and federal, tuition and other) from the DOE-25 forms that are in for each year. Lists the districts whose forms aren't. Charter schools aren't counted.")
@cache_response("finance_revenue_sources_state")
def get_state_revenue_sources(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_state_revenue_sources(session=session, year=year)

@router.get("/revenue-sources/district",
    response_model=List[DistrictRevenueSourcesGet],
    summary="Get where a district's money comes from",
    description="A district's revenue by source each year (property tax with SWEPT, state and federal, tuition and other), from its DOE-25 forms. Borrowing and transfers between funds aren't counted.")
@cache_response("finance_revenue_sources_district")
def get_district_revenue_sources(
    session: SessionDep,
    district_id: int = Query(..., description="District ID"),
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    return school_funding_service.get_district_revenue_sources(session=session, district_id=district_id, year=year)

@router.get("/state-expenditure-rollup", 
    response_model=List[ExpenditureStateRollupGet],
    summary="Get state level expenditure totals",
    description="Retrieves state level expenditure totals, optionally filtered by year. Pulled from https://www.education.nh.gov/who-we-are/division-of-educator-and-analytic-resources/bureau-of-education-statistics/financial-reports: State Average Cost Per Pupil and Total Expenditures",
    response_description="State level expenditure totals")
@cache_response("finance_state_expenditure_rollup")
def get_state_expenditure_rollup(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    """
    Get state level expenditure totals, optionally filtered by year.
    
    If year is provided, returns data for that specific year.
    If year is not provided, returns data for all available years in descending order (most recent first).
    
    The data includes:
    - Operating expenses (elementary, middle, high, total)
    - Current expenses (elementary, middle, high, total)
    - Total expenditures
    """
    return finance_service.get_state_expenditure_rollup(
        session=session,
        year=year
    )

@router.get("/state-expenditure", 
    response_model=List[ExpenditureStateTotalGet],
    summary="Get state level expenditure totals by entry type",
    description="Retrieves state level expenditure totals, optionally filtered by year and expenditure entry type.",
    response_description="State level expenditure totals by entry type")
@cache_response("finance_state_expenditure")
def get_state_expenditure(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by"),
    expenditure_entry_type_id: Optional[int] = Query(None, description="Optional expenditure entry type ID to filter by")
):
    """
    Get state level expenditure totals, optionally filtered by year and expenditure entry type.
    
    If year is provided, returns data for that specific year.
    If expenditure_entry_type_id is provided, returns data for that specific expenditure entry type.
    If neither is provided, returns data for all available years and entry types in descending order by year (most recent first).
    
    The data includes:
    - Year
    - Expenditure entry type ID
    - Expenditure value
    """
    return finance_service.get_state_expenditure(
        session=session,
        year=year,
        expenditure_entry_type_id=expenditure_entry_type_id
    )

@router.get("/state-revenue", 
    response_model=List[RevenueStateTotalGet],
    summary="Get state level revenue totals",
    description="Retrieves state level revenue totals, optionally filtered by year and revenue entry type.",
    response_description="State level revenue totals")
@cache_response("finance_state_revenue")
def get_state_revenue(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by"),
    revenue_entry_type_id: Optional[int] = Query(None, description="Optional revenue entry type ID to filter by")
):
    """
    Get state level revenue totals, optionally filtered by year and revenue entry type.
    
    If year is provided, returns data for that specific year.
    If revenue_entry_type_id is provided, returns data for that specific revenue entry type.
    If neither is provided, returns data for all available years and entry types in descending order by year (most recent first).
    
    The data includes:
    - Year
    - Revenue entry type ID
    - Revenue value
    """
    return finance_service.get_state_revenue(
        session=session,
        year=year,
        revenue_entry_type_id=revenue_entry_type_id
    )

@router.get("/state-adm", 
    response_model=List[DOEFormADMStateGet],
    summary="Get state level Average Daily Membership data",
    description="Retrieves state level Average Daily Membership (ADM) data in finance data, optionally filtered by year.",
    response_description="State level ADM data")
@cache_response("finance_state_adm")
def get_state_adm(
    session: SessionDep,
    year: Optional[int] = Query(None, description="Optional year to filter by")
):
    """
    Get state level Average Daily Membership (ADM) data, optionally filtered by year.
    
    If year is provided, returns data for that specific year.
    If year is not provided, returns data for all available years in descending order (most recent first).
    
    The data includes:
    - Year
    - Elementary school ADM
    - Middle school ADM
    - High school ADM
    - Total ADM
    """
    return finance_service.get_state_adm(
        session=session,
        year=year
    )

@router.get("/private-school/990",
    response_model=List[PrivateSchool990Get],
    summary="Get private school Form 990s",
    description="Retrieves who files each private school's IRS Form 990 (the school, an operator, or no one and why), with the filer's returns and their program service revenue lines",
    response_description="List of private schools' Form 990 filers and returns, returns oldest first")
@cache_response("finance_private_school_990")
def get_private_school_990(
    session: SessionDep,
    school_id: Optional[int] = Query(default=None, description="Filter by school ID")
):
    return finance_service.get_private_school_990(session=session, school_id=school_id)


@router.get("/private-school/tuition",
    response_model=List[PrivateSchoolTuitionGet],
    summary="Get private school tuition",
    description="Retrieves private schools' tuition as each publishes it on its own website: whether it does, the page, and its rates by grade band, with required fees",
    response_description="List of private school tuition, a row per school and school year, oldest year first")
@cache_response("finance_private_school_tuition")
def get_private_school_tuition(
    session: SessionDep,
    year: Optional[int] = Query(default=None, description="Filter by school year (by its end)"),
    school_id: Optional[int] = Query(default=None, description="Filter by school ID")
):
    return finance_service.get_private_school_tuition(session=session, year=year, school_id=school_id)
