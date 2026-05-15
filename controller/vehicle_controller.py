from db import MariaDB
from model.vehicle import Vehicle


class VehicleController:
    db: MariaDB
    TABLE_NAME = "vehicle"

    def __init__(self, db: MariaDB):
        self.db = db