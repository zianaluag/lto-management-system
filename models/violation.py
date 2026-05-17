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

    def __str__(self):
        return (
            f"-----\n"
            f"Violation ID: {self.violation_id}\tDate: {self.violation_date}\n"
            f"Driver ID: {self.driver_id}\tPlate No: {self.plate_no}\n"
            f"Type: {self.violation_type}\tFine: {self.fine_amount}\n"
            f"Location: {self.location}, {self.city}\n"
            f"Officer: {self.officer}\tStatus: {self.status}"
        )