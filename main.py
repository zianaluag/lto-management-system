from db import MariaDB
from controller.driver_controller import DriverController
from controller.vehicle_controller import VehicleController
from controller.registration_controller import RegistrationController
from controller.violation_controller import ViolationController
from view.main_window import MainWindow


if __name__ == "__main__":
    db = MariaDB(
        user="lto_admin",
        password="password123",
        database="lto",
    )

    driver_ctrl = DriverController(db)
    vehicle_ctrl = VehicleController(db)
    registration_ctrl = RegistrationController(db)
    violation_ctrl = ViolationController(db)

    window = MainWindow(driver_ctrl, vehicle_ctrl, registration_ctrl, violation_ctrl)
    window.start()

    db.close()