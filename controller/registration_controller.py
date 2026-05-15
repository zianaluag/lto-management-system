from db import MariaDB
from model.registration import Registration


class RegistrationController:
    db: MariaDB
    TABLE_NAME = "registration"

    def __init__(self, db: MariaDB):
        self.db = db

    def get_all_registrations(self):
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME}")
        raw_result = self.db.cur().fetchall()

        results: list[Registration] = []

        for row in raw_result:
            results.append(Registration(*row))

        return results
    
    
    def get_by_vehicle(self, plate_no: str) -> list[Registration]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE plate_no=%s ORDER BY registration_date DESC",
            (plate_no,)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Registration] = []

        for row in raw_result:
            results.append(Registration(*row))

        return results