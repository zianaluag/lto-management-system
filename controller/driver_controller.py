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
    

    
    def get_driver_by_id(self, driver_id: int) -> Driver | None:
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME} WHERE driver_id=%s", (driver_id,))
        raw_result = self.db.cur().fetchone()

        if raw_result is None:
            return None

        return Driver(*raw_result)