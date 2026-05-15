import datetime
from dataclasses import dataclass


@dataclass
class Driver:
    driver_id: int
    full_name: str | None = None
    birthdate: datetime.date | None = None
    sex: str | None = None
    address: str | None = None
    license_no: str | None = None
    license_type: str | None = None
    license_status: str | None = None
    license_issued: datetime.date | None = None
    license_expiry: datetime.date | None = None