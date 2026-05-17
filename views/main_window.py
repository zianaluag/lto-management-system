import tkinter as tk
from tkinter import ttk

from controllers.driver_controller import DriverController
from controllers.vehicle_controller import VehicleController
from controllers.registration_controller import RegistrationController
from controllers.violation_controller import ViolationController

from views.driver_tab import DriverTab
from views.vehicle_tab import VehicleTab
from views.registration_tab import RegistrationTab
from views.violation_tab import ViolationTab
from views.reports_tab import ReportsTab

class MainWindow:
    root: tk.Tk

    def __init__(
        self,
        driver_ctrl: DriverController,
        vehicle_ctrl: VehicleController,
        registration_ctrl: RegistrationController,
        violation_ctrl: ViolationController,
    ):
        self.driver_ctrl = driver_ctrl
        self.vehicle_ctrl = vehicle_ctrl
        self.registration_ctrl = registration_ctrl
        self.violation_ctrl = violation_ctrl

        self.root = tk.Tk()
        self.root.title("LTO Information Management System")
        self.root.geometry("900x600")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)


        # five empty tabs for the meanwhile
        self.driver_frame = ttk.Frame(self.notebook)
        self.vehicle_frame = ttk.Frame(self.notebook)
        self.registration_frame = ttk.Frame(self.notebook)
        self.violation_frame = ttk.Frame(self.notebook)
        self.reports_frame = ttk.Frame(self.notebook)

        self.notebook.add(self.driver_frame, text="Drivers")
        self.notebook.add(self.vehicle_frame, text="Vehicles")
        self.notebook.add(self.registration_frame, text="Registrations")
        self.notebook.add(self.violation_frame, text="Violations")
        self.notebook.add(self.reports_frame, text="Reports")

        DriverTab(self.driver_frame, self.driver_ctrl)
        VehicleTab(self.vehicle_frame, self.vehicle_ctrl)
        RegistrationTab(self.registration_frame, self.registration_ctrl)
        ViolationTab(self.violation_frame, self.violation_ctrl)
        ReportsTab(self.reports_frame, self.driver_ctrl, self.vehicle_ctrl, self.registration_ctrl, self.violation_ctrl)

    def start(self):
        self.root.mainloop()