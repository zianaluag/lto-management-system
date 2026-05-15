import tkinter as tk
from tkinter import ttk

from controller.driver_controller import DriverController
from controller.vehicle_controller import VehicleController
from controller.registration_controller import RegistrationController
from controller.violation_controller import ViolationController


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

    def start(self):
        self.root.mainloop()