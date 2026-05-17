import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

from controllers.violation_controller import ViolationController
from models.violation import Violation


class ViolationTab:
    violation_ctrl: ViolationController

    def __init__(self, parent: ttk.Frame, violation_ctrl: ViolationController):
        self.parent = parent
        self.violation_ctrl = violation_ctrl
        self.selected_id: int | None = None
        self.build()

    def build(self):
        columns = ("violation_id", "driver_id", "plate_no", "violation_type", "violation_date", "location", "city", "fine_amount", "status")
        self.tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=10)

        self.tree.heading("violation_id", text="ID")
        self.tree.heading("driver_id", text="Driver")
        self.tree.heading("plate_no", text="Plate")
        self.tree.heading("violation_type", text="Type")
        self.tree.heading("violation_date", text="Date")
        self.tree.heading("location", text="Location")
        self.tree.heading("city", text="City")
        self.tree.heading("fine_amount", text="Fine")
        self.tree.heading("status", text="Status")

        self.tree.column("violation_id", width=40)
        self.tree.column("driver_id", width=50)
        self.tree.column("plate_no", width=70)
        self.tree.column("violation_type", width=120)
        self.tree.column("violation_date", width=90)
        self.tree.column("location", width=100)
        self.tree.column("city", width=80)
        self.tree.column("fine_amount", width=70)
        self.tree.column("status", width=80)

        self.tree.pack(fill="x", padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)



        filter_frame = ttk.LabelFrame(self.parent, text="Filter by Driver")
        ttk.Label(filter_frame, text="Driver ID:").pack(side="left", padx=5)
        self.filter_driver = ttk.Entry(filter_frame, width=10)
        self.filter_driver.pack(side="left", padx=5)
        ttk.Button(filter_frame, text="Filter", command=self.on_filter_driver).pack(side="left", padx=5)
        ttk.Button(filter_frame, text="Show All", command=self.refresh).pack(side="left", padx=5)
        filter_frame.pack(fill="x", padx=5, pady=5, before=self.tree)

        form = ttk.LabelFrame(self.parent, text="Violation Details")
        form.pack(fill="x", padx=5, pady=5)



        ttk.Label(form, text="Driver ID:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        self.driver_id_entry = ttk.Entry(form, width=10)
        self.driver_id_entry.grid(row=0, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Plate No:").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        self.plate_entry = ttk.Entry(form, width=15)
        self.plate_entry.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Type:").grid(row=1, column=0, padx=5, pady=2, sticky="e")
        self.type_entry = ttk.Entry(form, width=25)
        self.type_entry.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form, text="Date (YYYY-MM-DD):").grid(row=1, column=2, padx=5, pady=2, sticky="e")
        self.date_entry = ttk.Entry(form, width=15)
        self.date_entry.grid(row=1, column=3, padx=5, pady=2)

        ttk.Label(form, text="Location:").grid(row=2, column=0, padx=5, pady=2, sticky="e")
        self.location_entry = ttk.Entry(form, width=25)
        self.location_entry.grid(row=2, column=1, padx=5, pady=2)

        ttk.Label(form, text="City:").grid(row=2, column=2, padx=5, pady=2, sticky="e")
        self.city_entry = ttk.Entry(form, width=15)
        self.city_entry.grid(row=2, column=3, padx=5, pady=2)

        ttk.Label(form, text="Fine Amount:").grid(row=3, column=0, padx=5, pady=2, sticky="e")
        self.fine_entry = ttk.Entry(form, width=15)
        self.fine_entry.grid(row=3, column=1, padx=5, pady=2)

        ttk.Label(form, text="Officer:").grid(row=3, column=2, padx=5, pady=2, sticky="e")
        self.officer_entry = ttk.Entry(form, width=20)
        self.officer_entry.grid(row=3, column=3, padx=5, pady=2)

        ttk.Label(form, text="Status:").grid(row=4, column=0, padx=5, pady=2, sticky="e")
        self.status_entry = ttk.Combobox(form, values=["unpaid", "paid", "contested"], state="readonly", width=15)
        self.status_entry.grid(row=4, column=1, padx=5, pady=2)

        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill="x", padx=5, pady=5)
        ttk.Button(btn_frame, text="Add", command=self.on_add).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Update Status", command=self.on_update_status).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Delete", command=self.on_delete).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=2)



        self.refresh()



    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        violations = self.violation_ctrl.get_all_violations()

        for v in violations:
            self.tree.insert("", "end", values=(
                v.violation_id, v.driver_id, v.plate_no, v.violation_type,
                v.violation_date, v.location, v.city, v.fine_amount, v.status,
            ))



    def on_row_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        values = self.tree.item(selection[0], "values")
        viol_id = int(values[0])

        self.clear_form()
        self.selected_id = viol_id

        if values[1]: self.driver_id_entry.insert(0, values[1])
        if values[2]: self.plate_entry.insert(0, values[2])
        if values[3]: self.type_entry.insert(0, values[3])
        if values[4]: self.date_entry.insert(0, values[4])
        if values[5]: self.location_entry.insert(0, values[5])
        if values[6]: self.city_entry.insert(0, values[6])
        if values[7]: self.fine_entry.insert(0, values[7])
        if values[8]: self.status_entry.set(values[8])



    def on_add(self):
        try:
            driver_id = int(self.driver_id_entry.get()) if self.driver_id_entry.get() else None
            fine = float(self.fine_entry.get()) if self.fine_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Number", "Driver ID must be an integer, fine must be a number.")
            return

        try:
            viol_date = datetime.strptime(self.date_entry.get(), "%Y-%m-%d").date() if self.date_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Date", "Date must be in YYYY-MM-DD format.")
            return

        viol = Violation(
            violation_id=0,
            driver_id=driver_id,
            plate_no=self.plate_entry.get() or None,
            violation_type=self.type_entry.get() or None,
            violation_date=viol_date,
            location=self.location_entry.get() or None,
            city=self.city_entry.get() or None,
            fine_amount=fine,
            officer=self.officer_entry.get() or None,
            status=self.status_entry.get() or "unpaid",
        )

        result = self.violation_ctrl.insert_violation(viol)
        if result is None:
            messagebox.showerror("Error", "Failed to add violation.")
            return
        
        messagebox.showinfo("Success", "Violation added.")

        self.refresh()
        self.clear_form()





    def on_update_status(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a violation to update.")
            return
        status = self.status_entry.get()
        if not status:
            messagebox.showerror("Missing", "Pick a status from the dropdown.")
            return


        result = self.violation_ctrl.update_status(self.selected_id, status)
        if result is None:
            messagebox.showerror("Error", "Failed to update status.")
            return
        
        messagebox.showinfo("Success", "Status updated.")
        self.refresh()
        self.clear_form()




    def on_delete(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a violation to delete.")
            return
        

        confirm = messagebox.askyesno("Confirm Delete", "Delete this violation?")

        if not confirm:
            return
        result = self.violation_ctrl.delete_violation(self.selected_id)

        if result is None:
            messagebox.showerror("Error", "Failed to delete violation.")
            return
        messagebox.showinfo("Success", "Violation deleted.")
        self.refresh()
        self.clear_form()



    def on_filter_driver(self):
        driver_str = self.filter_driver.get().strip()
        if not driver_str:
            self.refresh()
            return
        
        try:
            driver_id = int(driver_str)
        except ValueError:
            messagebox.showerror("Invalid", "Driver ID must be a number.")
            return
        violations = self.violation_ctrl.get_by_driver(driver_id)

        for item in self.tree.get_children():
            self.tree.delete(item)

        for v in violations:
            self.tree.insert("", "end", values=(
                v.violation_id, v.driver_id, v.plate_no, v.violation_type,
                v.violation_date, v.location, v.city, v.fine_amount, v.status,
            ))



    def clear_form(self):
        self.driver_id_entry.delete(0, tk.END)
        self.plate_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.location_entry.delete(0, tk.END)
        self.city_entry.delete(0, tk.END)
        self.fine_entry.delete(0, tk.END)
        self.officer_entry.delete(0, tk.END)
        self.status_entry.set("")
        self.selected_id = None