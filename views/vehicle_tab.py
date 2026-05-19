import customtkinter as ctk
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.vehicle_controller import VehicleController
from models.vehicle import Vehicle

# ── Design tokens ─────────────────────────────────────────────────────────────
NAVY       = "#1B2A4A"
GOLD       = "#F5A623"
BG         = "#F4F6FA"
SURFACE    = "#FFFFFF"
TEXT       = "#2D3748"
TEXT_MUTED = "#718096"
BORDER     = "#E2E8F0"
DANGER     = "#E74C3C"

VTYPE_COLORS = {
    "motorcycle": ("#EDE9FE", "#5B21B6"),
    "private":    ("#DBEAFE", "#1E40AF"),
    "public":     ("#D1FAE5", "#065F46"),
}


def _card(parent, **kw):
    return ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=12,
                        border_width=1, border_color=BORDER, **kw)

def _section_label(parent, text):
    ctk.CTkLabel(parent, text=text,
                 font=ctk.CTkFont(size=11, weight="bold"),
                 text_color=TEXT_MUTED).pack(anchor="w", padx=16, pady=(14, 2))
    ctk.CTkFrame(parent, height=1, fg_color=BORDER).pack(fill="x", padx=16, pady=(0, 10))

def _label(parent, text, row, col):
    ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=12),
                 text_color=TEXT_MUTED, anchor="e"
                 ).grid(row=row, column=col, padx=(12, 4), pady=6, sticky="e")

def _entry(parent, row, col, width=200, **kw):
    e = ctk.CTkEntry(parent, width=width, height=32, fg_color=BG,
                     border_color=BORDER, text_color=TEXT, corner_radius=6, **kw)
    e.grid(row=row, column=col, padx=(0, 12), pady=6, sticky="w")
    return e

def _combo(parent, values, row, col, width=180):
    c = ctk.CTkComboBox(parent, values=values, width=width, height=32,
                        fg_color=BG, border_color=BORDER, text_color=TEXT,
                        button_color=GOLD, button_hover_color="#E09515",
                        dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
                        dropdown_hover_color=BG, corner_radius=6, state="readonly")
    c.grid(row=row, column=col, padx=(0, 12), pady=6, sticky="w")
    return c


class VehicleTab:
    def __init__(self, parent: ctk.CTkFrame, vehicle_ctrl: VehicleController):
        self.parent        = parent
        self.vehicle_ctrl  = vehicle_ctrl
        self.selected_plate: str | None = None
        self._row_data: list = []
        self.build()

    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Search + filter card ──────────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")

        search_row = ctk.CTkFrame(top_card, fg_color="transparent")
        search_row.pack(fill="x", padx=16, pady=(14, 6))

        ctk.CTkLabel(search_row, text="Search by Make or Model",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).pack(side="left")

        self.search_entry = ctk.CTkEntry(
            search_row, width=260, height=32,
            placeholder_text="Toyota, Civic, etc…",
            fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=6)
        self.search_entry.pack(side="left", padx=(16, 6))
        self.search_entry.bind("<Return>", lambda e: self.on_search())

        ctk.CTkButton(search_row, text="Search", width=80, height=32,
                      fg_color=NAVY, hover_color="#243659",
                      text_color="white", corner_radius=6,
                      command=self.on_search).pack(side="left", padx=4)
        ctk.CTkButton(search_row, text="Show All", width=80, height=32,
                      fg_color="transparent", hover_color=BG,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=6, command=self.refresh).pack(side="left", padx=4)

        filter_row = ctk.CTkFrame(top_card, fg_color=BG, corner_radius=8)
        filter_row.pack(fill="x", padx=16, pady=(0, 14))

        ctk.CTkLabel(filter_row, text="Filter by Owner ID:",
                     font=ctk.CTkFont(size=12), text_color=TEXT_MUTED
                     ).pack(side="left", padx=(12, 4), pady=8)
        self.filter_owner = ctk.CTkEntry(
            filter_row, width=100, height=30,
            placeholder_text="Driver ID",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT, corner_radius=6)
        self.filter_owner.pack(side="left", padx=(0, 8), pady=8)
        self.filter_owner.bind("<Return>", lambda e: self.on_filter_owner())
        ctk.CTkButton(filter_row, text="Filter", width=70, height=30,
                      fg_color=NAVY, hover_color="#243659",
                      text_color="white", corner_radius=6,
                      command=self.on_filter_owner).pack(side="left")

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        _section_label(table_card, "VEHICLE RECORDS")

        col_specs = [
            ("Plate No",  90), ("Type",    110), ("Make",   110),
            ("Model",    110), ("Year",     60), ("Color",   90),
            ("Owner ID",  80),
        ]
        header = ctk.CTkFrame(table_card, fg_color=BG, corner_radius=6)
        header.pack(fill="x", padx=16, pady=(0, 4))
        for i, (name, w) in enumerate(col_specs):
            ctk.CTkLabel(header, text=name, width=w,
                         font=ctk.CTkFont(size=11, weight="bold"),
                         text_color=TEXT_MUTED, anchor="w"
                         ).grid(row=0, column=i, padx=4, pady=6, sticky="w")

        self.rows_frame = ctk.CTkScrollableFrame(
            table_card, height=220, fg_color="transparent",
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=TEXT_MUTED)
        self.rows_frame.pack(fill="x", padx=16, pady=(0, 12))
        self._col_specs = col_specs

        # ── Details form ──────────────────────────────────────────────────────
        form_card = _card(self.parent)
        form_card.grid(row=2, column=0, padx=20, pady=8, sticky="ew")
        _section_label(form_card, "VEHICLE DETAILS")

        fg = ctk.CTkFrame(form_card, fg_color="transparent")
        fg.pack(fill="x", padx=8, pady=(0, 4))
        for c in range(4):
            fg.columnconfigure(c, weight=1 if c % 2 else 0)

        _label(fg, "Plate No:",    0, 0); self.plate_entry   = _entry(fg, 0, 1, 140)
        _label(fg, "Engine No:",   0, 2); self.engine_entry  = _entry(fg, 0, 3, 200)
        _label(fg, "Chassis No:",  1, 0); self.chassis_entry = _entry(fg, 1, 1, 200)
        _label(fg, "Type:",        1, 2)
        self.type_entry = _combo(fg, ["motorcycle", "private", "public"], 1, 3, 160)
        _label(fg, "Make:",        2, 0); self.make_entry    = _entry(fg, 2, 1, 180)
        _label(fg, "Model:",       2, 2); self.model_entry   = _entry(fg, 2, 3, 180)
        _label(fg, "Year:",        3, 0); self.year_entry    = _entry(fg, 3, 1,  90)
        _label(fg, "Color:",       3, 2); self.color_entry   = _entry(fg, 3, 3, 140)
        _label(fg, "Owner ID:",    4, 0); self.owner_entry   = _entry(fg, 4, 1,  90)

        # ── Buttons ───────────────────────────────────────────────────────────
        btn_frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        btn_frame.grid(row=3, column=0, padx=20, pady=(4, 20), sticky="w")
        for label, bg, hover, cmd in [
            ("＋  Add",   NAVY,         "#243659", self.on_add),
            ("✎  Edit",  "#2563EB",    "#1D4ED8", self.on_edit),
            ("✕  Delete", DANGER,       "#C0392B", self.on_delete),
            ("↺  Clear",  "transparent","#E2E8F0", self.clear_form),
        ]:
            is_outline = bg == "transparent"
            ctk.CTkButton(btn_frame, text=label, width=110, height=36,
                          fg_color=bg, hover_color=hover,
                          text_color=TEXT if is_outline else "white",
                          border_width=1 if is_outline else 0,
                          border_color=BORDER, corner_radius=8,
                          font=ctk.CTkFont(size=13),
                          command=cmd).pack(side="left", padx=(0, 8))

        self.refresh()

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, vehicles):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data = vehicles
        for i, v in enumerate(vehicles):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)
            values = [v.plate_no, v.vehicle_type, v.make, v.model,
                      v.year, v.color, v.owner_id]
            for j, (val, (_, w)) in enumerate(zip(values, self._col_specs)):
                if j == 1 and val:   # type badge
                    cell = ctk.CTkFrame(rf, fg_color="transparent", width=w)
                    cell.grid(row=0, column=j, padx=4, pady=4, sticky="w")
                    bg_c, fg_c = VTYPE_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                    ctk.CTkLabel(cell, text=str(val), fg_color=bg_c,
                                 text_color=fg_c, corner_radius=4,
                                 font=ctk.CTkFont(size=11, weight="bold"),
                                 width=w - 8, height=22).pack(anchor="w")
                else:
                    ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                 width=w, font=ctk.CTkFont(size=12),
                                 text_color=TEXT, anchor="w"
                                 ).grid(row=0, column=j, padx=4, pady=6, sticky="w")
            rf.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))
            for child in rf.winfo_children():
                child.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))

    def _on_row_click(self, idx):
        if idx >= len(self._row_data):
            return
        v = self.vehicle_ctrl.get_vehicle_by_plate(self._row_data[idx].plate_no)
        if v is None:
            return
        self.clear_form()
        self.selected_plate = v.plate_no
        self.plate_entry.insert(0, v.plate_no)
        if v.engine_no:   self.engine_entry.insert(0, v.engine_no)
        if v.chassis_no:  self.chassis_entry.insert(0, v.chassis_no)
        if v.vehicle_type: self.type_entry.set(v.vehicle_type)
        if v.make:        self.make_entry.insert(0, v.make)
        if v.model:       self.model_entry.insert(0, v.model)
        if v.year:        self.year_entry.insert(0, str(v.year))
        if v.color:       self.color_entry.insert(0, v.color)
        if v.owner_id:    self.owner_entry.insert(0, str(v.owner_id))

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def refresh(self):
        self._render_rows(self.vehicle_ctrl.get_all_vehicles())

    def on_add(self):
        try:
            year     = int(self.year_entry.get())  if self.year_entry.get()  else None
            owner_id = int(self.owner_entry.get()) if self.owner_entry.get() else None
        except ValueError:
            show_error("Invalid Number", "Year and Owner ID must be numbers.")
            return
        if not self.plate_entry.get():
            show_error("Missing", "Plate No is required.")
            return
        vehicle = Vehicle(
            plate_no=self.plate_entry.get(),
            engine_no=self.engine_entry.get() or None,
            chassis_no=self.chassis_entry.get() or None,
            vehicle_type=self.type_entry.get() or None,
            make=self.make_entry.get() or None,
            model=self.model_entry.get() or None,
            year=year, color=self.color_entry.get() or None, owner_id=owner_id,
        )
        if self.vehicle_ctrl.insert_vehicle(vehicle) is None:
            show_error("Failed to add vehicle."); return
        show_success("Vehicle added.")
        self.refresh(); self.clear_form()

    def on_edit(self):
        if self.selected_plate is None:
            show_warning("Select a vehicle to edit."); return
        try:
            year     = int(self.year_entry.get())  if self.year_entry.get()  else None
            owner_id = int(self.owner_entry.get()) if self.owner_entry.get() else None
        except ValueError:
            show_error("Invalid Number", "Year and Owner ID must be numbers."); return
        vehicle = Vehicle(
            plate_no=self.selected_plate,
            engine_no=self.engine_entry.get() or None,
            chassis_no=self.chassis_entry.get() or None,
            vehicle_type=self.type_entry.get() or None,
            make=self.make_entry.get() or None,
            model=self.model_entry.get() or None,
            year=year, color=self.color_entry.get() or None, owner_id=owner_id,
        )
        if self.vehicle_ctrl.update_vehicle(vehicle) is None:
            show_error("Failed to update vehicle."); return
        show_success("Vehicle updated.")
        self.refresh(); self.clear_form()


    def on_delete(self):
        if self.selected_plate is None:
            show_warning("Select a vehicle to delete."); return
        if not show_confirm("Delete this vehicle?"): return
        result = self.vehicle_ctrl.delete_vehicle(self.selected_plate)
        if result is False:
            show_error("Cannot Delete", "This vehicle still has registrations or violations on record. Remove those first.")
            return
        if result is None:
            show_error("Failed to delete vehicle.")
            return
        show_success("Vehicle deleted.")
        self.refresh(); self.clear_form()

    def on_search(self):
        kw = self.search_entry.get().strip()
        if not kw: self.refresh(); return
        self._render_rows(self.vehicle_ctrl.search_by_make_or_model(kw))

    def on_filter_owner(self):
        s = self.filter_owner.get().strip()
        if not s: self.refresh(); return
        try:
            owner_id = int(s)
        except ValueError:
            show_error("Invalid", "Owner ID must be a number."); return
        self._render_rows(self.vehicle_ctrl.get_vehicles_by_owner(owner_id))

    def clear_form(self):
        for e in [self.plate_entry, self.engine_entry, self.chassis_entry,
                  self.make_entry, self.model_entry, self.year_entry,
                  self.color_entry, self.owner_entry]:
            e.delete(0, "end")
        self.type_entry.set("")
        self.selected_plate = None

    def on_row_select(self, event): pass