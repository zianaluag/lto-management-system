import tkinter as tk
from tkinter import ttk, messagebox

from controllers.vehicle_controller import VehicleController
from models.vehicle import Vehicle


class VehicleTab:
    vehicle_ctrl: VehicleController

    def __init__(self, parent: ttk.Frame, vehicle_ctrl: VehicleController):
        self.parent = parent
        self.vehicle_ctrl = vehicle_ctrl
        self.selected_plate: str | None = None
        self.build()

    def build(self):
        columns = ("plate_no", "vehicle_type", "make", "model", "year", "color", "owner_id")
        self.tree = ttk.Treeview(self.parent, columns=columns, show="headings", height=10)

        self.tree.heading("plate_no", text="Plate No")
        self.tree.heading("vehicle_type", text="Type")
        self.tree.heading("make", text="Make")
        self.tree.heading("model", text="Model")
        self.tree.heading("year", text="Year")
        self.tree.heading("color", text="Color")
        self.tree.heading("owner_id", text="Owner ID")

        self.tree.column("plate_no", width=80)
        self.tree.column("vehicle_type", width=100)
        self.tree.column("make", width=100)
        self.tree.column("model", width=100)
        self.tree.column("year", width=60)
        self.tree.column("color", width=80)
        self.tree.column("owner_id", width=80)

        self.tree.pack(fill="x", padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)


        search_frame = ttk.LabelFrame(self.parent, text="Search by Make or Model")
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5, pady=5)
        ttk.Button(search_frame, text="Search", command=self.on_search).pack(side="left", padx=5)
        ttk.Button(search_frame, text="Show All", command=self.refresh).pack(side="left", padx=5)
        search_frame.pack(fill="x", padx=5, pady=5, before=self.tree)



        filter_frame = ttk.LabelFrame(self.parent, text="Filter by Owner")
        ttk.Label(filter_frame, text="Owner ID:").pack(side="left", padx=5)
        self.filter_owner = ttk.Entry(filter_frame, width=10)
        self.filter_owner.pack(side="left", padx=5)
        ttk.Button(filter_frame, text="Filter", command=self.on_filter_owner).pack(side="left", padx=5)
        filter_frame.pack(fill="x", padx=5, pady=5, before=self.tree)



        form = ttk.LabelFrame(self.parent, text="Vehicle Details")
        form.pack(fill="x", padx=5, pady=5)

        ttk.Label(form, text="Plate No:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        self.plate_entry = ttk.Entry(form, width=15)
        self.plate_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Engine No:").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        self.engine_entry = ttk.Entry(form, width=20)
        self.engine_entry.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Chassis No:").grid(row=1, column=0, padx=5, pady=2, sticky="e")
        self.chassis_entry = ttk.Entry(form, width=20)
        self.chassis_entry.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form, text="Type:").grid(row=1, column=2, padx=5, pady=2, sticky="e")
        self.type_entry = ttk.Combobox(form, values=["motorcycle", "private", "public"], state="readonly", width=15)
        self.type_entry.grid(row=1, column=3, padx=5, pady=2)

        ttk.Label(form, text="Make:").grid(row=2, column=0, padx=5, pady=2, sticky="e")
        self.make_entry = ttk.Entry(form, width=20)
        self.make_entry.grid(row=2, column=1, padx=5, pady=2)

        ttk.Label(form, text="Model:").grid(row=2, column=2, padx=5, pady=2, sticky="e")
        self.model_entry = ttk.Entry(form, width=20)
        self.model_entry.grid(row=2, column=3, padx=5, pady=2)

        ttk.Label(form, text="Year:").grid(row=3, column=0, padx=5, pady=2, sticky="e")
        self.year_entry = ttk.Entry(form, width=10)
        self.year_entry.grid(row=3, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form, text="Color:").grid(row=3, column=2, padx=5, pady=2, sticky="e")
        self.color_entry = ttk.Entry(form, width=15)
        self.color_entry.grid(row=3, column=3, padx=5, pady=2)

        ttk.Label(form, text="Owner ID:").grid(row=4, column=0, padx=5, pady=2, sticky="e")
        self.owner_entry = ttk.Entry(form, width=10)
        self.owner_entry.grid(row=4, column=1, padx=5, pady=2, sticky="w")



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
        vehicles = self.vehicle_ctrl.get_all_vehicles()
        for v in vehicles:
            self.tree.insert("", "end", values=(
                v.plate_no, v.vehicle_type, v.make, v.model, v.year, v.color, v.owner_id,
            ))



    def on_row_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        plate_no = self.tree.item(selection[0], "values")[0]
        vehicle = self.vehicle_ctrl.get_vehicle_by_plate(plate_no)
        if vehicle is None:
            return

        self.clear_form()
        self.selected_plate = plate_no

        self.plate_entry.insert(0, vehicle.plate_no)
        if vehicle.engine_no: self.engine_entry.insert(0, vehicle.engine_no)
        if vehicle.chassis_no: self.chassis_entry.insert(0, vehicle.chassis_no)
        if vehicle.vehicle_type: self.type_entry.set(vehicle.vehicle_type)
        if vehicle.make: self.make_entry.insert(0, vehicle.make)
        if vehicle.model: self.model_entry.insert(0, vehicle.model)
        if vehicle.year: self.year_entry.insert(0, str(vehicle.year))
        if vehicle.color: self.color_entry.insert(0, vehicle.color)
        if vehicle.owner_id: self.owner_entry.insert(0, str(vehicle.owner_id))



    def on_add(self):
        try:
            year = int(self.year_entry.get()) if self.year_entry.get() else None
            owner_id = int(self.owner_entry.get()) if self.owner_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Number", "Year and Owner ID must be numbers.")
            return

        if not self.plate_entry.get():
            messagebox.showerror("Missing", "Plate No is required.")
            return

        vehicle = Vehicle(
            plate_no=self.plate_entry.get(),
            engine_no=self.engine_entry.get() or None,
            chassis_no=self.chassis_entry.get() or None,
            vehicle_type=self.type_entry.get() or None,
            make=self.make_entry.get() or None,
            model=self.model_entry.get() or None,
            year=year,
            color=self.color_entry.get() or None,
            owner_id=owner_id,
        )

        result = self.vehicle_ctrl.insert_vehicle(vehicle)
        if result is None:
            messagebox.showerror("Error", "Failed to add vehicle.")
            return
        messagebox.showinfo("Success", "Vehicle added.")
        self.refresh()
        self.clear_form()




    def on_edit(self):
        if self.selected_plate is None:
            messagebox.showwarning("No Selection", "Select a vehicle to edit.")
            return

        try:
            year = int(self.year_entry.get()) if self.year_entry.get() else None
            owner_id = int(self.owner_entry.get()) if self.owner_entry.get() else None
        except ValueError:
            messagebox.showerror("Invalid Number", "Year and Owner ID must be numbers.")
            return

        vehicle = Vehicle(
            plate_no=self.selected_plate,
            engine_no=self.engine_entry.get() or None,
            chassis_no=self.chassis_entry.get() or None,
            vehicle_type=self.type_entry.get() or None,
            make=self.make_entry.get() or None,
            model=self.model_entry.get() or None,
            year=year,
            color=self.color_entry.get() or None,
            owner_id=owner_id,
        )

        result = self.vehicle_ctrl.update_vehicle(vehicle)
        if result is None:
            messagebox.showerror("Error", "Failed to update vehicle.")
            return
        messagebox.showinfo("Success", "Vehicle updated.")
        self.refresh()
        self.clear_form()



    def on_delete(self):
        if self.selected_plate is None:
            messagebox.showwarning("No Selection", "Select a vehicle to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", "Delete this vehicle?")
        if not confirm:
            return
        result = self.vehicle_ctrl.delete_vehicle(self.selected_plate)
        if result is None:
            messagebox.showerror("Error", "Failed to delete vehicle.")
            return
        messagebox.showinfo("Success", "Vehicle deleted.")
        self.refresh()
        self.clear_form()



    def on_search(self):
        keyword = self.search_entry.get().strip()
        if not keyword:
            self.refresh()
            return
        vehicles = self.vehicle_ctrl.search_by_make_or_model(keyword)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for v in vehicles:
            self.tree.insert("", "end", values=(
                v.plate_no, v.vehicle_type, v.make, v.model, v.year, v.color, v.owner_id,
            ))




    def on_filter_owner(self):
        owner_str = self.filter_owner.get().strip()
        if not owner_str:
            self.refresh()
            return
        try:
            owner_id = int(owner_str)
        except ValueError:
            messagebox.showerror("Invalid", "Owner ID must be a number.")
            return
        vehicles = self.vehicle_ctrl.get_vehicles_by_owner(owner_id)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for v in vehicles:
            self.tree.insert("", "end", values=(
                v.plate_no, v.vehicle_type, v.make, v.model, v.year, v.color, v.owner_id,
            ))




    def clear_form(self):
        self.plate_entry.delete(0, tk.END)
        self.engine_entry.delete(0, tk.END)
        self.chassis_entry.delete(0, tk.END)
        self.type_entry.set("")
        self.make_entry.delete(0, tk.END)
        self.model_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.color_entry.delete(0, tk.END)
        self.owner_entry.delete(0, tk.END)
        self.selected_plate = None