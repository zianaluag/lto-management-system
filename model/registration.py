import datetime
from dataclasses import dataclass


@dataclass
class Registration:
    registration_no: int
    plate_no: str | None = None
    registration_date: datetime.date | None = None
    expiry_date: datetime.date | None = None
    status: str | None = None