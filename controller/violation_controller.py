from db import MariaDB
from model.violation import Violation


class ViolationController:
    db: MariaDB
    TABLE_NAME = "violation"

    def __init__(self, db: MariaDB):
        self.db = db