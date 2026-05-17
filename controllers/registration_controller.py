import pymysql
from sql_connector import MariaDB
from models.registration import Registration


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
    

    def insert_registration(self, registration: Registration) -> bool | None:
        try:
            self.db.cur().execute(
                f"INSERT INTO {self.TABLE_NAME}(plate_no, registration_date, expiry_date, status) VALUES (%s,%s,%s,%s)",
                (
                    registration.plate_no,
                    registration.registration_date,
                    registration.expiry_date,
                    registration.status
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        
    def update_registration(self, registration: Registration) -> bool | None:
        try:
            self.db.cur().execute(
                f"UPDATE {self.TABLE_NAME} SET plate_no=%s, registration_date=%s, expiry_date=%s, status=%s WHERE registration_no=%s",
                (
                    registration.plate_no,
                    registration.registration_date,
                    registration.expiry_date,
                    registration.status,
                    registration.registration_no
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

    def delete_registration(self, registration_no: int) -> bool | None:
        try:
            self.db.cur().execute(
                f"DELETE FROM {self.TABLE_NAME} WHERE registration_no=%s",
                (registration_no,)
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

        
    def get_expired_as_of(self, as_of_date) -> list:
        self.db.cur().execute(
            f"""SELECT r.registration_no, r.plate_no, v.make, v.model, v.year,
                       r.registration_date, r.expiry_date, r.status
                FROM {self.TABLE_NAME} r JOIN vehicle v ON r.plate_no=v.plate_no
                WHERE r.expiry_date < %s
                ORDER BY r.expiry_date DESC""",
            (as_of_date,)
        )
        return self.db.cur().fetchall()