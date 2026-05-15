from db import MariaDB
from model.driver import Driver


class DriverController:
    db: MariaDB
    TABLE_NAME = "driver"

    def __init__(self, db: MariaDB):
        self.db = db