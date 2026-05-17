import pymysql
from sql_connector import MariaDB
from models.violation import Violation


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
    

    def insert_violation(self, violation: Violation) -> bool | None:
        try:
            self.db.cur().execute(
                f"INSERT INTO {self.TABLE_NAME}(driver_id, plate_no, violation_type, violation_date, location, city, fine_amount, officer, status) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (
                    violation.driver_id,
                    violation.plate_no,
                    violation.violation_type,
                    violation.violation_date,
                    violation.location,
                    violation.city,
                    violation.fine_amount,
                    violation.officer,
                    violation.status
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

    def update_status(self, violation_id: int, status: str) -> bool | None:
        try:
            self.db.cur().execute(
                f"UPDATE {self.TABLE_NAME} SET status=%s WHERE violation_id=%s",
                (status, violation_id)
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

    def delete_violation(self, violation_id: int) -> bool | None:
        try:
            self.db.cur().execute(
                f"DELETE FROM {self.TABLE_NAME} WHERE violation_id=%s",
                (violation_id,)
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        
    
    def get_by_driver_in_date_range(self, driver_id: int, start_date, end_date) -> list[Violation]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE driver_id=%s AND violation_date BETWEEN %s AND %s ORDER BY violation_date",
            (driver_id, start_date, end_date)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Violation] = []

        for row in raw_result:
            results.append(Violation(*row))

        return results
    
    def get_count_by_type_for_year(self, year: int) -> list:
        self.db.cur().execute(
            f"SELECT violation_type, COUNT(*) FROM {self.TABLE_NAME} WHERE YEAR(violation_date)=%s GROUP BY violation_type ORDER BY COUNT(*) DESC",
            (year,)
        )
        return self.db.cur().fetchall()
    

    
    def get_vehicles_by_city(self, city: str) -> list:
        self.db.cur().execute(
            f"""SELECT DISTINCT v.plate_no, v.make, v.model, v.year, v.color, v.vehicle_type
                FROM {self.TABLE_NAME} viol JOIN vehicle v ON viol.plate_no=v.plate_no
                WHERE viol.city=%s""",
            (city,)
        )
        return self.db.cur().fetchall()