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


        form = ttk.LabelFrame(self.parent, text="Driver Details")
        form.pack(fill="x", padx=5, pady=5)

        ttk.Label(form, text="Full Name:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        self.name_entry = ttk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Birthdate (YYYY-MM-DD):").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        self.birthdate_entry = ttk.Entry(form, width=15)
        self.birthdate_entry.grid(row=0, column=3, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Sex:").grid(row=1, column=0, padx=5, pady=2, sticky="e")
        self.sex_entry = ttk.Combobox(form, values=["M", "F"], width=5, state="readonly")
        self.sex_entry.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Address:").grid(row=1, column=2, padx=5, pady=2, sticky="e")
        self.address_entry = ttk.Entry(form, width=30)
        self.address_entry.grid(row=1, column=3, padx=5, pady=2)

        ttk.Label(form, text="License No:").grid(row=2, column=0, padx=5, pady=2, sticky="e")
        self.license_no_entry = ttk.Entry(form, width=20)
        self.license_no_entry.grid(row=2, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="License Type:").grid(row=2, column=2, padx=5, pady=2, sticky="e")
        self.license_type_entry = ttk.Combobox(form, values=["Student", "Non-Professional", "Professional"], width=18, state="readonly")
        self.license_type_entry.grid(row=2, column=3, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="License Status:").grid(row=3, column=0, padx=5, pady=2, sticky="e")
        self.license_status_entry = ttk.Combobox(form, values=["valid", "expired", "suspended", "revoked"], width=18, state="readonly")
        self.license_status_entry.grid(row=3, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Issued (YYYY-MM-DD):").grid(row=3, column=2, padx=5, pady=2, sticky="e")
        self.issued_entry = ttk.Entry(form, width=15)
        self.issued_entry.grid(row=3, column=3, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Expiry (YYYY-MM-DD):").grid(row=4, column=0, padx=5, pady=2, sticky="e")
        self.expiry_entry = ttk.Entry(form, width=15)
        self.expiry_entry.grid(row=4, column=1, padx=5, pady=2, sticky="w")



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