from db import MariaDB
from model.driver import Driver


class DriverController:
    db: MariaDB
    TABLE_NAME = "driver"

    def __init__(self, db: MariaDB):
        self.db = db

    def get_all_drivers(self):
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME}")
        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results