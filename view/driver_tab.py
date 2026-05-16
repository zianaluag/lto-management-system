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
        columns = ("driver_id", "full_name", "birthdate", "sex", "license_no", "license_type", "license_status")
        self.tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=10)

        self.tree.heading("driver_id", text="ID")
        self.tree.heading("full_name", text="Name")
        self.tree.heading("birthdate", text="Birthdate")
        self.tree.heading("sex", text="Sex")
        self.tree.heading("license_no", text="License No")
        self.tree.heading("license_type", text="Type")
        self.tree.heading("license_status", text="Status")

        self.tree.column("driver_id", width=40)
        self.tree.column("full_name", width=180)
        self.tree.column("birthdate", width=100)
        self.tree.column("sex", width=40)
        self.tree.column("license_no", width=120)
        self.tree.column("license_type", width=140)
        self.tree.column("license_status", width=100)

        self.tree.pack(fill="x", padx=5, pady=5)


        self.refresh()


    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        drivers = self.driver_ctrl.get_all_drivers()
        for d in drivers:
            self.tree.insert("", "end", values=(
                d.driver_id,
                d.full_name,
                d.birthdate,
                d.sex,
                d.license_no,
                d.license_type,
                d.license_status,
            ))