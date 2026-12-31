import logging
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy import text
from sqlmodel import Session

from app.schema.home_value_schema import StateHomeValueGet, TownHomeValueGet

logger = logging.getLogger(__name__)


class HomeValueService:
    def get_towns(self, session: Session, *, town_id: Optional[int] = None, year: Optional[int] = None) -> List[TownHomeValueGet]:
        """Each town's home value by month, oldest first: one town, one year, or both. Asked for neither, each town's
        newest month"""
        try:
            newest = "" if town_id is not None or year is not None else \
                "AND v.month = (SELECT MAX(month) FROM town_home_value n WHERE n.town_id_fk = v.town_id_fk)"
            rows = session.execute(text(f"""
                SELECT v.town_id_fk AS town_id, t.name AS town_name, v.month, v.value
                FROM town_home_value v JOIN town t ON t.id = v.town_id_fk
                WHERE (CAST(:town_id AS INTEGER) IS NULL OR v.town_id_fk = :town_id)
                  AND (CAST(:year AS INTEGER) IS NULL
                       OR v.month BETWEEN make_date(CAST(:year AS INTEGER), 1, 1) AND make_date(CAST(:year AS INTEGER), 12, 31))
                  {newest}
                ORDER BY t.name, v.month
            """), {"town_id": town_id, "year": year}).mappings().all()
            return [TownHomeValueGet(**r) for r in rows]
        except Exception as e:
            logger.error(f"Error fetching town home values: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch town home values")

    def get_state(self, session: Session) -> List[StateHomeValueGet]:
        """The state's home value for each month on file, oldest first"""
        try:
            return [StateHomeValueGet(**r) for r in session.execute(text(
                "SELECT month, value FROM state_home_value ORDER BY month")).mappings().all()]
        except Exception as e:
            logger.error(f"Error fetching state home values: {e}")
            raise HTTPException(status_code=500, detail="Failed to fetch state home values")


home_value_service = HomeValueService()
