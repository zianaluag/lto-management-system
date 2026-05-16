import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

from controller.driver_controller import DriverController
from controller.vehicle_controller import VehicleController
from controller.registration_controller import RegistrationController
from controller.violation_controller import ViolationController


class ReportsTab:
    driver_ctrl: DriverController
    vehicle_ctrl: VehicleController
    registration_ctrl: RegistrationController
    violation_ctrl: ViolationController

    def __init__(
        self,
        parent: ttk.Frame,
        driver_ctrl: DriverController,
        vehicle_ctrl: VehicleController,
        registration_ctrl: RegistrationController,
        violation_ctrl: ViolationController,
    ):
        self.parent = parent
        self.driver_ctrl = driver_ctrl
        self.vehicle_ctrl = vehicle_ctrl
        self.registration_ctrl = registration_ctrl
        self.violation_ctrl = violation_ctrl

        self.notebook = ttk.Notebook(self.parent)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)