from db import MariaDB
from model.registration import Registration


class RegistrationController:
    db: MariaDB
    TABLE_NAME = "registration"

    def __init__(self, db: MariaDB):
        self.db = db