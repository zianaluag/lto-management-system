import tkinter as tk
from tkinter import ttk

from controller.driver_controller import DriverController


class DriverTab:
    driver_ctrl: DriverController

    def __init__(self, parent: ttk.Frame, driver_ctrl: DriverController):
        self.parent = parent
        self.driver_ctrl = driver_ctrl
        self.selected_id: int | None = None
        self.build()

    def build(self):
        pass