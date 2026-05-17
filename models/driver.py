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

    def __str__(self):
        return (
            f"-----\n"
            f"Driver ID: {self.driver_id}\t\tName: {self.full_name}\n"
            f"Birthdate: {self.birthdate}\tSex: {self.sex}\n"
            f"Address: {self.address}\n"
            f"License No: {self.license_no}\tType: {self.license_type}\n"
            f"Status: {self.license_status}\n"
            f"Issued: {self.license_issued}\tExpiry: {self.license_expiry}"
        )