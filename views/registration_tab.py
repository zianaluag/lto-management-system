import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox

from controllers.registration_controller import RegistrationController
from models.registration import Registration


class RegistrationTab:
    registration_ctrl: RegistrationController

    def __init__(self, parent: ttk.Frame, registration_ctrl: RegistrationController):
        self.parent = parent
        self.registration_ctrl = registration_ctrl
        self.selected_id: int | None = None
        self.build()

    def build(self):
        columns = ("registration_no", "plate_no", "registration_date", "expiry_date", "status")
        self.tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=10)

        self.tree.heading("registration_no", text="Reg No")
        self.tree.heading("plate_no", text="Plate No")
        self.tree.heading("registration_date", text="Registered")
        self.tree.heading("expiry_date", text="Expires")
        self.tree.heading("status", text="Status")

        self.tree.column("registration_no", width=60)
        self.tree.column("plate_no", width=100)
        self.tree.column("registration_date", width=120)
        self.tree.column("expiry_date", width=120)
        self.tree.column("status", width=100)

        self.tree.pack(fill="x", padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)




        filter_frame = ttk.LabelFrame(self.parent, text="Filter by Vehicle")
        ttk.Label(filter_frame, text="Plate No:").pack(side="left", padx=5)
        self.filter_plate = ttk.Entry(filter_frame, width=15)
        self.filter_plate.pack(side="left", padx=5)
        ttk.Button(filter_frame, text="Show History", command=self.on_filter_plate).pack(side="left", padx=5)
        ttk.Button(filter_frame, text="Show All", command=self.refresh).pack(side="left", padx=5)
        filter_frame.pack(fill="x", padx=5, pady=5, before=self.tree)

        form = ttk.LabelFrame(self.parent, text="Registration Details")
        form.pack(fill="x", padx=5, pady=5)

        ttk.Label(form, text="Plate No:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        self.plate_entry = ttk.Entry(form, width=15)
        self.plate_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Status:").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        self.status_entry = ttk.Combobox(form, values=["active", "expired", "suspended"], state="readonly", width=15)
        self.status_entry.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Registered (YYYY-MM-DD):").grid(row=1, column=0, padx=5, pady=2, sticky="e")
        self.reg_date_entry = ttk.Entry(form, width=15)
        self.reg_date_entry.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form, text="Expires (YYYY-MM-DD):").grid(row=1, column=2, padx=5, pady=2, sticky="e")
        self.exp_date_entry = ttk.Entry(form, width=15)
        self.exp_date_entry.grid(row=1, column=3, padx=5, pady=2)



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
        regs = self.registration_ctrl.get_all_registrations()
        for r in regs:
            self.tree.insert("", "end", values=(
                r.registration_no, r.plate_no, r.registration_date, r.expiry_date, r.status,
            ))


    def on_row_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        values = self.tree.item(selection[0], "values")
        reg_id = int(values[0])

        self.clear_form()
        self.selected_id = reg_id

        if values[1]: self.plate_entry.insert(0, values[1])
        if values[2]: self.reg_date_entry.insert(0, values[2])
        if values[3]: self.exp_date_entry.insert(0, values[3])
        if values[4]: self.status_entry.set(values[4])




    def on_add(self):
        try:
            reg_date = datetime.strptime(self.reg_date_entry.get(), "%Y-%m-%d").date() if self.reg_date_entry.get() else None
            exp_date = datetime.strptime(self.exp_date_entry.get(), "%Y-%m-%d").date() if self.exp_date_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Date", "Dates must be in YYYY-MM-DD format.")
            return

        if not self.plate_entry.get():
            messagebox.showerror("Missing", "Plate No is required.")
            return

        reg = Registration(
            registration_no=0,
            plate_no=self.plate_entry.get(),
            registration_date=reg_date,
            expiry_date=exp_date,
            status=self.status_entry.get() or None,
        )

        result = self.registration_ctrl.insert_registration(reg)
        if result is None:
            messagebox.showerror("Error", "Failed to add registration.")
            return
        messagebox.showinfo("Success", "Registration added.")
        self.refresh()
        self.clear_form()



    def on_edit(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a registration to edit.")
            return

        try:
            reg_date = datetime.strptime(self.reg_date_entry.get(), "%Y-%m-%d").date() if self.reg_date_entry.get() else None
            exp_date = datetime.strptime(self.exp_date_entry.get(), "%Y-%m-%d").date() if self.exp_date_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Date", "Dates must be in YYYY-MM-DD format.")
            return

        reg = Registration(
            registration_no=self.selected_id,
            plate_no=self.plate_entry.get() or None,
            registration_date=reg_date,
            expiry_date=exp_date,
            status=self.status_entry.get() or None,
        )

        result = self.registration_ctrl.update_registration(reg)
        if result is None:
            messagebox.showerror("Error", "Failed to update registration.")
            return
        messagebox.showinfo("Success", "Registration updated.")
        self.refresh()
        self.clear_form()



    def on_delete(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a registration to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", "Delete this registration?")
        if not confirm:
            return
        result = self.registration_ctrl.delete_registration(self.selected_id)
        if result is None:
            messagebox.showerror("Error", "Failed to delete registration.")
            return
        messagebox.showinfo("Success", "Registration deleted.")
        self.refresh()
        self.clear_form()


    def on_filter_plate(self):
        plate = self.filter_plate.get().strip()
        if not plate:
            self.refresh()
            return
        regs = self.registration_ctrl.get_by_vehicle(plate)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for r in regs:
            self.tree.insert("", "end", values=(
                r.registration_no, r.plate_no, r.registration_date, r.expiry_date, r.status,
            ))




    def clear_form(self):
        self.plate_entry.delete(0, tk.END)
        self.reg_date_entry.delete(0, tk.END)
        self.exp_date_entry.delete(0, tk.END)
        self.status_entry.set("")
        self.selected_id = None