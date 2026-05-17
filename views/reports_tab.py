import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

from controllers.driver_controller import DriverController
from controllers.vehicle_controller import VehicleController
from controllers.registration_controller import RegistrationController
from controllers.violation_controller import ViolationController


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


        self.build_drivers_by_license_type()
        self.build_drivers_by_license_status()
        self.build_drivers_by_age_range()
        self.build_drivers_by_sex()
        self.build_expired_suspended_licenses()
        self.build_vehicles_by_owner()
        self.build_expired_registrations()
        self.build_violations_by_driver()
        self.build_violation_count_by_type()
        self.build_vehicles_by_city()


    def build_drivers_by_license_type(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="By License Type")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="License Type:").pack(side="left", padx=5)
        type_combo = ttk.Combobox(input_frame, values=["Student", "Non-Professional", "Professional"], state="readonly", width=18)
        type_combo.pack(side="left", padx=5)

        columns = ("driver_id", "full_name", "birthdate", "sex", "license_no", "license_status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("driver_id", text="ID")
        tree.heading("full_name", text="Name")
        tree.heading("birthdate", text="Birthdate")
        tree.heading("sex", text="Sex")
        tree.heading("license_no", text="License No")
        tree.heading("license_status", text="Status")
        tree.pack(fill="both", expand=True, padx=5, pady=5)



        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            license_type = type_combo.get()
            if not license_type:
                return
            
            drivers = self.driver_ctrl.filter_by_license_type(license_type)
            for d in drivers:
                tree.insert("", "end", values=(
                    d.driver_id, d.full_name, d.birthdate, d.sex,
                    d.license_no, d.license_status,
                ))

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)
    


    def build_drivers_by_license_status(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="By License Status")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="Status:").pack(side="left", padx=5)
        status_combo = ttk.Combobox(input_frame, values=["valid", "expired", "suspended", "revoked"], state="readonly", width=15)
        status_combo.pack(side="left", padx=5)

        columns = ("driver_id", "full_name", "license_no", "license_type", "license_status", "license_expiry")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)
        tree.heading("driver_id", text="ID")
        tree.heading("full_name", text="Name")
        tree.heading("license_no", text="License No")
        tree.heading("license_type", text="Type")
        tree.heading("license_status", text="Status")
        tree.heading("license_expiry", text="Expiry")
        tree.pack(fill="both", expand=True, padx=5, pady=5)

        def on_generate():
            for item in tree.get_children():
                tree.delete(item)
            status = status_combo.get()
            if not status:
                return
            drivers = self.driver_ctrl.filter_by_license_status(status)
            for d in drivers:
                tree.insert("", "end", values=(
                    d.driver_id, d.full_name, d.license_no,
                    d.license_type, d.license_status, d.license_expiry,
                ))

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)

    
    def build_drivers_by_age_range(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="By Age Range")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="Min Age:").pack(side="left", padx=5)
        min_entry = ttk.Entry(input_frame, width=5)
        min_entry.pack(side="left", padx=5)
        ttk.Label(input_frame, text="Max Age:").pack(side="left", padx=5)
        max_entry = ttk.Entry(input_frame, width=5)
        max_entry.pack(side="left", padx=5)

        columns = ("driver_id", "full_name", "birthdate", "sex", "license_type", "license_status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("driver_id", text="ID")
        tree.heading("full_name", text="Name")
        tree.heading("birthdate", text="Birthdate")
        tree.heading("sex", text="Sex")
        tree.heading("license_type", text="Type")
        tree.heading("license_status", text="Status")

        tree.pack(fill="both", expand=True, padx=5, pady=5)


        def on_generate():
            for item in tree.get_children():
                tree.delete(item)


            try:
                min_age = int(min_entry.get())
                max_age = int(max_entry.get())
            except ValueError:
                messagebox.showerror("Invalid", "Min and Max age must be integers.")
                return
            drivers = self.driver_ctrl.filter_by_age_and_sex(min_age, max_age)

            for d in drivers:
                tree.insert("", "end", values=(
                    d.driver_id, d.full_name, d.birthdate, d.sex,
                    d.license_type, d.license_status,
                ))

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)

    

    def build_drivers_by_sex(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="By Sex")


        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="Sex:").pack(side="left", padx=5)
        sex_combo = ttk.Combobox(input_frame, values=["M", "F"], state="readonly", width=5)
        sex_combo.pack(side="left", padx=5)

        columns = ("driver_id", "full_name", "birthdate", "sex", "license_type", "license_status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("driver_id", text="ID")
        tree.heading("full_name", text="Name")
        tree.heading("birthdate", text="Birthdate")
        tree.heading("sex", text="Sex")
        tree.heading("license_type", text="Type")
        tree.heading("license_status", text="Status")

        tree.pack(fill="both", expand=True, padx=5, pady=5)


        def on_generate():
            for item in tree.get_children():
                tree.delete(item)
            sex = sex_combo.get()

            if not sex:
                return
            drivers = self.driver_ctrl.filter_by_age_and_sex(0, 200, sex)

            for d in drivers:
                tree.insert("", "end", values=(
                    d.driver_id, d.full_name, d.birthdate, d.sex,
                    d.license_type, d.license_status,
                ))

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)

    

    def build_expired_suspended_licenses(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Expired/Suspended Licenses")

        columns = ("driver_id", "full_name", "license_no", "license_type", "license_status", "license_expiry")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("driver_id", text="ID")
        tree.heading("full_name", text="Name")
        tree.heading("license_no", text="License No")
        tree.heading("license_type", text="Type")
        tree.heading("license_status", text="Status")
        tree.heading("license_expiry", text="Expiry")

        tree.pack(fill="both", expand=True, padx=5, pady=5)


        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            expired = self.driver_ctrl.filter_by_license_status("expired")
            suspended = self.driver_ctrl.filter_by_license_status("suspended")

            for d in expired + suspended:
                tree.insert("", "end", values=(
                    d.driver_id, d.full_name, d.license_no,
                    d.license_type, d.license_status, d.license_expiry,
                ))

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill="x", padx=5, pady=5)

        ttk.Button(btn_frame, text="Generate", command=on_generate).pack(side="left", padx=5)


    
    def build_vehicles_by_owner(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Vehicles by Owner")


        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="Driver ID:").pack(side="left", padx=5)
        driver_entry = ttk.Entry(input_frame, width=10)
        driver_entry.pack(side="left", padx=5)

        columns = ("plate_no", "vehicle_type", "make", "model", "year", "color")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("plate_no", text="Plate No")
        tree.heading("vehicle_type", text="Type")
        tree.heading("make", text="Make")
        tree.heading("model", text="Model")
        tree.heading("year", text="Year")
        tree.heading("color", text="Color")

        tree.pack(fill="both", expand=True, padx=5, pady=5)

        def on_generate():
            for item in tree.get_children():
                tree.delete(item)


            try:
                owner_id = int(driver_entry.get())
            except ValueError:
                messagebox.showerror("Invalid", "Driver ID must be a number.")
                return
            vehicles = self.vehicle_ctrl.get_vehicles_by_owner(owner_id)

            for v in vehicles:
                tree.insert("", "end", values=(
                    v.plate_no, v.vehicle_type, v.make, v.model, v.year, v.color,
                ))

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)


    def build_expired_registrations(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Expired Registrations")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(input_frame, text="As of (YYYY-MM-DD):").pack(side="left", padx=5)
        date_entry = ttk.Entry(input_frame, width=15)
        date_entry.pack(side="left", padx=5)

        columns = ("reg_no", "plate_no", "make", "model", "year", "reg_date", "expiry", "status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)


        tree.heading("reg_no", text="Reg No")
        tree.heading("plate_no", text="Plate No")
        tree.heading("make", text="Make")
        tree.heading("model", text="Model")
        tree.heading("year", text="Year")
        tree.heading("reg_date", text="Registered")
        tree.heading("expiry", text="Expiry")
        tree.heading("status", text="Status")

        tree.pack(fill="both", expand=True, padx=5, pady=5)


        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            try:
                as_of = datetime.strptime(date_entry.get(), "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Invalid Date", "Use YYYY-MM-DD format.")
                return
            
            rows = self.registration_ctrl.get_expired_as_of(as_of)
            for r in rows:
                tree.insert("", "end", values=r)

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)

    

    def build_violations_by_driver(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Violations by Driver")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(input_frame, text="Driver ID:").pack(side="left", padx=5)
        driver_entry = ttk.Entry(input_frame, width=8)
        driver_entry.pack(side="left", padx=5)
        ttk.Label(input_frame, text="From:").pack(side="left", padx=5)
        start_entry = ttk.Entry(input_frame, width=12)
        start_entry.pack(side="left", padx=5)
        ttk.Label(input_frame, text="To:").pack(side="left", padx=5)
        end_entry = ttk.Entry(input_frame, width=12)
        end_entry.pack(side="left", padx=5)

        columns = ("violation_id", "plate_no", "violation_type", "date", "location", "city", "fine", "status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("violation_id", text="ID")
        tree.heading("plate_no", text="Plate No")
        tree.heading("violation_type", text="Type")
        tree.heading("date", text="Date")
        tree.heading("location", text="Location")
        tree.heading("city", text="City")
        tree.heading("fine", text="Fine")
        tree.heading("status", text="Status")

        tree.pack(fill="both", expand=True, padx=5, pady=5)


        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            try:
                driver_id = int(driver_entry.get())
                start = datetime.strptime(start_entry.get(), "%Y-%m-%d").date()
                end = datetime.strptime(end_entry.get(), "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Invalid", "Check Driver ID and date format (YYYY-MM-DD).")
                return
            
            violations = self.violation_ctrl.get_by_driver_in_date_range(driver_id, start, end)
            for v in violations:
                tree.insert("", "end", values=(
                    v.violation_id, v.plate_no, v.violation_type,
                    v.violation_date, v.location, v.city, v.fine_amount, v.status,
                ))


        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)


    def build_violation_count_by_type(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Violation Count by Type")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="Year:").pack(side="left", padx=5)
        year_entry = ttk.Entry(input_frame, width=8)
        year_entry.pack(side="left", padx=5)

        columns = ("violation_type", "count")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("violation_type", text="Violation Type")
        tree.heading("count", text="Count")

        tree.pack(fill="both", expand=True, padx=5, pady=5)

        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            try:
                year = int(year_entry.get())
            except ValueError:
                messagebox.showerror("Invalid", "Year must be a number.")
                return
            
            rows = self.violation_ctrl.get_count_by_type_for_year(year)
            for r in rows:
                tree.insert("", "end", values=r)

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)



    def build_vehicles_by_city(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Vehicles in Violations by City")

        input_frame = ttk.Frame(frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(input_frame, text="City:").pack(side="left", padx=5)
        city_entry = ttk.Entry(input_frame, width=20)
        city_entry.pack(side="left", padx=5)

        columns = ("plate_no", "make", "model", "year", "color", "vehicle_type")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        tree.heading("plate_no", text="Plate No")
        tree.heading("make", text="Make")
        tree.heading("model", text="Model")
        tree.heading("year", text="Year")
        tree.heading("color", text="Color")
        tree.heading("vehicle_type", text="Type")

        tree.pack(fill="both", expand=True, padx=5, pady=5)

        def on_generate():
            for item in tree.get_children():
                tree.delete(item)

            city = city_entry.get().strip()

            if not city:
                return
            
            rows = self.violation_ctrl.get_vehicles_by_city(city)
            for r in rows:
                tree.insert("", "end", values=r)

        ttk.Button(input_frame, text="Generate", command=on_generate).pack(side="left", padx=5)