import pymysql
from sql_connector import MariaDB
from models.driver import Driver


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
    
    def insert_driver(self, driver: Driver) -> bool | None:
        try:
            self.db.cur().execute(
                f"INSERT INTO {self.TABLE_NAME}(full_name, birthdate, sex, address, license_no, license_type, license_status, license_issued, license_expiry) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (
                    driver.full_name,
                    driver.birthdate,
                    driver.sex,
                    driver.address,
                    driver.license_no,
                    driver.license_type,
                    driver.license_status,
                    driver.license_issued,
                    driver.license_expiry
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None



    def update_driver(self, driver: Driver) -> bool | None:
        try:
            self.db.cur().execute(
                f"UPDATE {self.TABLE_NAME} SET full_name=%s, birthdate=%s, sex=%s, address=%s, license_no=%s, license_type=%s, license_status=%s, license_issued=%s, license_expiry=%s WHERE driver_id=%s",
                (
                    driver.full_name,
                    driver.birthdate,
                    driver.sex,
                    driver.address,
                    driver.license_no,
                    driver.license_type,
                    driver.license_status,
                    driver.license_issued,
                    driver.license_expiry,
                    driver.driver_id
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        


    def delete_driver(self, driver_id: int) -> bool | None:
        # check first if the driver owns any vehicle
        self.db.cur().execute("SELECT COUNT(*) FROM vehicle WHERE owner_id=%s", (driver_id,))
        if self.db.cur().fetchone()[0] > 0:
            return False

        # then check if the driver has any violation on record
        self.db.cur().execute("SELECT COUNT(*) FROM violation WHERE driver_id=%s", (driver_id,))
        if self.db.cur().fetchone()[0] > 0:
            return False

        try:
            self.db.cur().execute(
                f"DELETE FROM {self.TABLE_NAME} WHERE driver_id=%s",
                (driver_id,)
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

    def search_by_name(self, name: str) -> list[Driver]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE full_name LIKE %s",
            (f"%{name}%",)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results
    


    def filter_by_license_type(self, license_type: str) -> list[Driver]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE license_type=%s",
            (license_type,)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results
    

    def filter_by_license_status(self, status: str) -> list[Driver]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE license_status=%s",
            (status,)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results
    
    def filter_by_age_and_sex(self, min_age: int, max_age: int, sex: str | None = None) -> list[Driver]:
        # use DATEDIFF/365 so the age accounts for whether the birthday has happened yet this year
        if sex is None:
            self.db.cur().execute(
                f"SELECT * FROM {self.TABLE_NAME} WHERE FLOOR(DATEDIFF(CURDATE(), birthdate) / 365) BETWEEN %s AND %s",
                (min_age, max_age)
            )
        else:
            self.db.cur().execute(
                f"SELECT * FROM {self.TABLE_NAME} WHERE FLOOR(DATEDIFF(CURDATE(), birthdate) / 365) BETWEEN %s AND %s AND sex=%s",
                (min_age, max_age, sex)
            )

        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results


    def filter_by_type_and_status(self, license_type: str, status: str) -> list[Driver]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE license_type=%s AND license_status=%s",
            (license_type, status)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Driver] = []

        for row in raw_result:
            results.append(Driver(*row))

        return results