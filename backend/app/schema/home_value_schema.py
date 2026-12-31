from datetime import date

from pydantic import BaseModel


class StateHomeValueGet(BaseModel):
    month: date  # the month's last day
    value: int  # Zillow's Home Value Index: the typical home's market value, in dollars


class TownHomeValueGet(StateHomeValueGet):
    town_id: int
    town_name: str
