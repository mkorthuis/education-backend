from typing import List, Optional

from sqlalchemy import text
from sqlmodel import Session

from app.schema.home_value_schema import StateHomeValueGet, TownHomeValueGet
from app.service.dataset_query import fail


class HomeValueService:
    def get_towns(self, session: Session, *, town_id: Optional[int] = None, year: Optional[int] = None) -> List[TownHomeValueGet]:
        """Each town's home value by month, oldest first: one town, one year, or both. Asked for neither, each town's
        newest month"""
        try:
            newest = "" if town_id is not None or year is not None else \
                "AND (v.town_id_fk, v.month) IN (SELECT town_id_fk, MAX(month) FROM town_home_value GROUP BY town_id_fk)"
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
        except Exception:
            raise fail("town home values")

    def get_state(self, session: Session) -> List[StateHomeValueGet]:
        """The state's home value for each month on file, oldest first"""
        try:
            return [StateHomeValueGet(**r) for r in session.execute(text(
                "SELECT month, value FROM state_home_value ORDER BY month")).mappings().all()]
        except Exception:
            raise fail("state home values")


home_value_service = HomeValueService()
