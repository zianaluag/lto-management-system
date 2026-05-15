import datetime
from dataclasses import dataclass


@dataclass
class Violation:
    violation_id: int
    driver_id: int | None = None
    plate_no: str | None = None
    violation_type: str | None = None
    violation_date: datetime.date | None = None
    location: str | None = None
    city: str | None = None
    fine_amount: float | None = None
    officer: str | None = None
    status: str | None = None