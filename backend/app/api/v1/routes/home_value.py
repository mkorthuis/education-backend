from typing import List, Optional

from fastapi import APIRouter, Query

from app.api.v1.deps import SessionDep
from app.core.cache import cache_response
from app.schema.home_value_schema import StateHomeValueGet, TownHomeValueGet
from app.service.public.home_value_service import home_value_service

# Mounted at /finance/home-value
router = APIRouter()

ABOUT = (
    " From Zillow's Home Value Index (zillow.com/research/data): the typical home's market value, houses and condos "
    "together, smoothed and seasonally adjusted. It isn't an assessed value. Data provided by Zillow; credit Zillow "
    "wherever it's shown."
)


@router.get("/town", response_model=List[TownHomeValueGet], summary="Get towns' home values",
            description="The typical home's value in each town by month: a town's every month (from 2000 for most), a year's "
                        "months, or, with neither, each town's newest. Zillow has none for a few of the smallest towns." + ABOUT)
@cache_response("home_value_town")
def get_town_home_values(
    session: SessionDep,
    town_id: Optional[int] = Query(default=None, description="Filter by town ID"),
    year: Optional[int] = Query(default=None, description="Only this calendar year's months"),
):
    return home_value_service.get_towns(session=session, town_id=town_id, year=year)


@router.get("/state", response_model=List[StateHomeValueGet], summary="Get the state's home values",
            description="The typical home's value in New Hampshire, for each month on file." + ABOUT)
@cache_response("home_value_state")
def get_state_home_values(session: SessionDep):
    return home_value_service.get_state(session=session)
