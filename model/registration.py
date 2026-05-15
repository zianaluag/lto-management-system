import datetime
from dataclasses import dataclass


@dataclass
class Registration:
    registration_no: int
    plate_no: str | None = None
    registration_date: datetime.date | None = None
    expiry_date: datetime.date | None = None
    status: str | None = None

    def __str__(self):
        return (
            f"-----\n"
            f"Registration No: {self.registration_no}\tPlate No: {self.plate_no}\n"
            f"Registered: {self.registration_date}\tExpires: {self.expiry_date}\n"
            f"Status: {self.status}"
        )