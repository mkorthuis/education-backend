from datetime import date

from sqlmodel import Field

from .base import BaseMixin


# -------------------- Home values --------------------
# Zillow's Home Value Index: the typical market value of a home, by month (its last day), in whole dollars

class TownHomeValue(BaseMixin, table=True):
    """The typical home value in a town for a month"""
    __tablename__ = "town_home_value"

    town_id_fk: int = Field(foreign_key="town.id")
    month: date
    value: int


class StateHomeValue(BaseMixin, table=True):
    """The typical home value in New Hampshire for a month"""
    __tablename__ = "state_home_value"

    month: date
    value: int
    source_url: str
