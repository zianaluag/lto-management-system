import pymysql
from sql_connector import MariaDB
from models.vehicle import Vehicle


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

    def get_vehicle_by_plate(self, plate_no: str) -> Vehicle | None:
        self.db.cur().execute(f"SELECT * FROM {self.TABLE_NAME} WHERE plate_no=%s", (plate_no,))
        raw_result = self.db.cur().fetchone()

        if raw_result is None:
            return None

        return Vehicle(*raw_result)
    

    def insert_vehicle(self, vehicle: Vehicle) -> bool | None:
        try:
            self.db.cur().execute(
                f"INSERT INTO {self.TABLE_NAME}(plate_no, engine_no, chassis_no, vehicle_type, make, model, year, color, owner_id) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (
                    vehicle.plate_no,
                    vehicle.engine_no,
                    vehicle.chassis_no,
                    vehicle.vehicle_type,
                    vehicle.make,
                    vehicle.model,
                    vehicle.year,
                    vehicle.color,
                    vehicle.owner_id
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        
    
    def update_vehicle(self, vehicle: Vehicle) -> bool | None:
        try:
            self.db.cur().execute(
                f"UPDATE {self.TABLE_NAME} SET engine_no=%s, chassis_no=%s, vehicle_type=%s, make=%s, model=%s, year=%s, color=%s, owner_id=%s WHERE plate_no=%s",
                (
                    vehicle.engine_no,
                    vehicle.chassis_no,
                    vehicle.vehicle_type,
                    vehicle.make,
                    vehicle.model,
                    vehicle.year,
                    vehicle.color,
                    vehicle.owner_id,
                    vehicle.plate_no
                )
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        

    def delete_vehicle(self, plate_no: str) -> bool | None:
        # check first if there are any registrations for this vehicle
        self.db.cur().execute("SELECT COUNT(*) FROM registration WHERE plate_no=%s", (plate_no,))
        if self.db.cur().fetchone()[0] > 0:
            return False

        # then check if there are any violations for this vehicle
        self.db.cur().execute("SELECT COUNT(*) FROM violation WHERE plate_no=%s", (plate_no,))
        if self.db.cur().fetchone()[0] > 0:
            return False

        try:
            self.db.cur().execute(
                f"DELETE FROM {self.TABLE_NAME} WHERE plate_no=%s",
                (plate_no,)
            )
            self.db.commit()
            return True
        except pymysql.Error as e:
            print(f"A database error occurred: {e}")
            return None
        
    
    def get_vehicles_by_owner(self, owner_id: int) -> list[Vehicle]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE owner_id=%s",
            (owner_id,)
        )
        raw_result = self.db.cur().fetchall()

        results: list[Vehicle] = []

        for row in raw_result:
            results.append(Vehicle(*row))

        return results
    

    def search_by_make_or_model(self, keyword: str) -> list[Vehicle]:
        self.db.cur().execute(
            f"SELECT * FROM {self.TABLE_NAME} WHERE make LIKE %s OR model LIKE %s",
            (f"%{keyword}%", f"%{keyword}%")
        )
        raw_result = self.db.cur().fetchall()

        results: list[Vehicle] = []

        for row in raw_result:
            results.append(Vehicle(*row))

        return results