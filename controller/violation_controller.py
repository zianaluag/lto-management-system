from db import MariaDB
from model.violation import Violation


class ViolationController:
    db: MariaDB
    TABLE_NAME = "violation"

    def __init__(self, db: MariaDB):
        self.db = db


    def get_all_violations(self):
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME}")
        raw_result = self.db.cur().fetchall()

        results: list[Violation] = []

        for row in raw_result:
            results.append(Violation(*row))

        return results
    

    def get_by_driver(self, driver_id: int) -> list[Violation]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE driver_id=%s ORDER BY violation_date DESC",
            (driver_id,)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Violation] = []

        for row in raw_result:
            results.append(Violation(*row))

        return results