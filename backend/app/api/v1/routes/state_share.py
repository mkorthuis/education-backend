from fastapi import APIRouter

from app.api.v1.deps import SessionDep
from app.core.cache import cache_response
from app.schema.state_share_schema import StateShareModelGet
from app.service.public.state_share_service import state_share_service

# Mounted at /finance/state-share
router = APIRouter()


@router.get("/model", response_model=StateShareModelGet, summary="Get what the state share model starts from",
            description="For the page on the state paying a larger share of school costs: New Hampshire's school revenue "
                        "in the latest year with every town's figures, by the Census Bureau's definitions (SWEPT is "
                        "state money); every state's share of its school revenue by year (Census); each town's school "
                        "taxes, valuations, tax rates, adequacy aid and Census household figures; and the state's "
                        "General Fund and Education Trust Fund revenue sources with their rates.")
@cache_response("state_share_model")
def get_state_share_model(session: SessionDep):
    return state_share_service.get_model(session=session)
