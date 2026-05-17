import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

from controllers.driver_controller import DriverController
from models.driver import Driver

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
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)




        search_frame = ttk.LabelFrame(self.parent, text="Search by Name")

        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5, pady=5)
        ttk.Button(search_frame, text="Search", command=self.on_search).pack(side="left", padx=5)
        ttk.Button(search_frame, text="Show All", command=self.refresh).pack(side="left", padx=5)

        search_frame.pack(fill="x", padx=5, pady=5, before=self.tree)




        filter_frame = ttk.LabelFrame(self.parent, text="Filters")

        ttk.Label(filter_frame, text="License Type:").pack(side="left", padx=5)
        self.filter_type = ttk.Combobox(filter_frame, values=["All", "Student", "Non-Professional", "Professional"], state="readonly", width=18)
        self.filter_type.set("All")
        self.filter_type.pack(side="left", padx=5)
        self.filter_type.bind("<<ComboboxSelected>>", self.on_filter)

        ttk.Label(filter_frame, text="Status:").pack(side="left", padx=5)
        self.filter_status = ttk.Combobox(filter_frame, values=["All", "valid", "expired", "suspended", "revoked"], state="readonly", width=15)
        self.filter_status.set("All")
        self.filter_status.pack(side="left", padx=5)
        self.filter_status.bind("<<ComboboxSelected>>", self.on_filter)

        filter_frame.pack(fill="x", padx=5, pady=5, before=self.tree)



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


        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill="x", padx=5, pady=5)

        ttk.Button(btn_frame, text="Add", command=self.on_add).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Edit", command=self.on_edit).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Delete", command=self.on_delete).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=2)

        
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

    def on_add(self):
        try:
            birthdate = datetime.strptime(self.birthdate_entry.get(), "%Y-%m-%d").date() if self.birthdate_entry.get() else None
            issued = datetime.strptime(self.issued_entry.get(), "%Y-%m-%d").date() if self.issued_entry.get() else None
            expiry = datetime.strptime(self.expiry_entry.get(), "%Y-%m-%d").date() if self.expiry_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Date", "Dates must be in YYYY-MM-DD format.")
            return

        driver = Driver(
            driver_id=0,
            full_name=self.name_entry.get() or None,
            birthdate=birthdate,
            sex=self.sex_entry.get() or None,
            address=self.address_entry.get() or None,
            license_no=self.license_no_entry.get() or None,
            license_type=self.license_type_entry.get() or None,
            license_status=self.license_status_entry.get() or None,
            license_issued=issued,
            license_expiry=expiry,
        )

        result = self.driver_ctrl.insert_driver(driver)
        if result is None:
            messagebox.showerror("Error", "Failed to add driver.")
            return

        messagebox.showinfo("Success", "Driver added.")
        self.refresh()
        self.clear_form()

    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.birthdate_entry.delete(0, tk.END)
        self.sex_entry.set("")
        self.address_entry.delete(0, tk.END)
        self.license_no_entry.delete(0, tk.END)
        self.license_type_entry.set("")
        self.license_status_entry.set("")
        self.issued_entry.delete(0, tk.END)
        self.expiry_entry.delete(0, tk.END)
        self.selected_id = None
    


    def on_row_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return

        driver_id = int(self.tree.item(selection[0], "values")[0])
        driver = self.driver_ctrl.get_driver_by_id(driver_id)
        if driver is None:
            return

        self.selected_id = driver_id
        self.clear_form()
        self.selected_id = driver_id

        if driver.full_name: self.name_entry.insert(0, driver.full_name)
        if driver.birthdate: self.birthdate_entry.insert(0, str(driver.birthdate))
        if driver.sex: self.sex_entry.set(driver.sex)
        if driver.address: self.address_entry.insert(0, driver.address)
        if driver.license_no: self.license_no_entry.insert(0, driver.license_no)
        if driver.license_type: self.license_type_entry.set(driver.license_type)
        if driver.license_status: self.license_status_entry.set(driver.license_status)
        if driver.license_issued: self.issued_entry.insert(0, str(driver.license_issued))
        if driver.license_expiry: self.expiry_entry.insert(0, str(driver.license_expiry))


    def on_edit(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a driver to edit.")
            return

        try:
            birthdate = datetime.strptime(self.birthdate_entry.get(), "%Y-%m-%d").date() if self.birthdate_entry.get() else None
            issued = datetime.strptime(self.issued_entry.get(), "%Y-%m-%d").date() if self.issued_entry.get() else None
            expiry = datetime.strptime(self.expiry_entry.get(), "%Y-%m-%d").date() if self.expiry_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Date", "Dates must be in YYYY-MM-DD format.")
            return

        driver = Driver(
            driver_id=self.selected_id,
            full_name=self.name_entry.get() or None,
            birthdate=birthdate,
            sex=self.sex_entry.get() or None,
            address=self.address_entry.get() or None,
            license_no=self.license_no_entry.get() or None,
            license_type=self.license_type_entry.get() or None,
            license_status=self.license_status_entry.get() or None,
            license_issued=issued,
            license_expiry=expiry,
        )

        result = self.driver_ctrl.update_driver(driver)
        if result is None:
            messagebox.showerror("Error", "Failed to update driver.")
            return

        messagebox.showinfo("Success", "Driver updated.")
        self.refresh()
        self.clear_form()


    def on_delete(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a driver to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this driver?")
        if not confirm:
            return

        result = self.driver_ctrl.delete_driver(self.selected_id)
        if result is None:
            messagebox.showerror("Error", "Failed to delete driver.")
            return

        messagebox.showinfo("Success", "Driver deleted.")
        self.refresh()
        self.clear_form()


    def on_search(self):
        keyword = self.search_entry.get().strip()
        if not keyword:
            self.refresh()
            return

        drivers = self.driver_ctrl.search_by_name(keyword)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for d in drivers:
            self.tree.insert("", "end", values=(
                d.driver_id, d.full_name, d.birthdate, d.sex,
                d.license_no, d.license_type, d.license_status,
            ))


    def on_filter(self, event):
        license_type = self.filter_type.get()
        license_status = self.filter_status.get()

        if license_type != "All":
            drivers = self.driver_ctrl.filter_by_license_type(license_type)
        elif license_status != "All":
            drivers = self.driver_ctrl.filter_by_license_status(license_status)
        else:
            self.refresh()
            return

        for item in self.tree.get_children():
            self.tree.delete(item)
        for d in drivers:
            self.tree.insert("", "end", values=(
                d.driver_id, d.full_name, d.birthdate, d.sex,
                d.license_no, d.license_type, d.license_status,
            ))