from db import MariaDB
from model.vehicle import Vehicle


class VehicleController:
    db: MariaDB
    TABLE_NAME = "vehicle"

    def __init__(self, db: MariaDB):
        self.db = db

    def get_all_vehicles(self):
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME}")
        raw_result = self.db.cur().fetchall()

        results: list[Vehicle] = []

        for row in raw_result:
            results.append(Vehicle(*row))

        return results