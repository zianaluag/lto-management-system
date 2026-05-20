import customtkinter as ctk
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.vehicle_controller import VehicleController
from models.vehicle import Vehicle

# ── Design tokens ─────────────────────────────────────────────────────────────
NAVY        = "#1B2A4A"
NAVY_HOVER  = "#243659"
GOLD        = "#F5A623"
GOLD_HOVER  = "#E09515"
RED_RACE    = "#C0392B"
BG          = "#F4F6FA"
SURFACE     = "#FFFFFF"
TEXT        = "#2D3748"
TEXT_MUTED  = "#718096"
BORDER      = "#E2E8F0"
DANGER      = "#E74C3C"
BTN_BLUE    = "#2563EB"
BTN_BLUE_HV = "#1D4ED8"

VTYPE_COLORS = {
    "A":  ("#EDE9FE", "#5B21B6"),
    "A1": ("#F3E8FF", "#7C3AED"),
    "B":  ("#DBEAFE", "#1E40AF"),
    "B1": ("#E0F2FE", "#0369A1"),
    "B2": ("#CFFAFE", "#0E7490"),
    "C":  ("#FEF9C3", "#854D0E"),
    "D":  ("#D1FAE5", "#065F46"),
    "BE": ("#FFE4E6", "#9F1239"),
    "CE": ("#FEE2E2", "#7F1D1D"),
}

COL_SPECS = [
    ("Plate No",  90), ("Type",    130), ("Make",   110),
    ("Model",    130), ("Year",     60), ("Color",   90),
    ("Owner ID", 100),
]


def _card(parent, **kw):
    return ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=12,
                        border_width=1, border_color=BORDER, **kw)

def _racing_divider(parent):
    div = ctk.CTkFrame(parent, fg_color="transparent")
    div.pack(fill="x", padx=16, pady=(4, 10))
    ctk.CTkFrame(div, height=3, fg_color=GOLD,     corner_radius=2).pack(fill="x")
    ctk.CTkFrame(div, height=2, fg_color=RED_RACE, corner_radius=2).pack(fill="x", pady=(2, 0))

def _section_label(parent, text):
    ctk.CTkLabel(parent, text=text,
                 font=ctk.CTkFont(size=11, weight="bold"),
                 text_color=TEXT_MUTED).pack(anchor="w", padx=16, pady=(14, 0))
    _racing_divider(parent)


# ── Vehicle Modal ─────────────────────────────────────────────────────────────
class VehicleModal(ctk.CTkToplevel):

    def __init__(self, parent, vehicle_ctrl: VehicleController,
                 vehicle: Vehicle | None = None, on_save=None):
        super().__init__(parent)
        self.vehicle_ctrl = vehicle_ctrl
        self.vehicle      = vehicle
        self.on_save      = on_save
        self.is_edit      = vehicle is not None

        self.title("Edit Vehicle" if self.is_edit else "Add New Vehicle")
        self.resizable(False, False)
        self.configure(fg_color=BG)
        self.attributes("-topmost", True) 
        self._build()
        if self.is_edit:
            self._prefill()
        self.after(100, self._center)
        self.after(200, self._safe_grab)

    def _center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")

    def _safe_grab(self):
        try:
            self.attributes("-topmost", False)
            self.grab_set()
            self.focus_force()
        except Exception:
            pass

    def _build(self):
        # ── Header ────────────────────────────────────────────────────────────
        header = ctk.CTkFrame(self, fg_color=NAVY, corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        icon  = "✎  " if self.is_edit else "＋  "
        title = "Edit Vehicle" if self.is_edit else "Add New Vehicle"
        ctk.CTkLabel(header, text=f"{icon}{title}",
                     font=ctk.CTkFont(size=15, weight="bold"),
                     text_color=GOLD).pack(side="left", padx=20, pady=16)

        stripe = ctk.CTkFrame(self, fg_color="transparent", height=5)
        stripe.pack(fill="x")
        ctk.CTkFrame(stripe, height=3, fg_color=GOLD).place(relx=0, rely=0, relwidth=1)
        ctk.CTkFrame(stripe, height=2, fg_color=RED_RACE).place(relx=0, rely=0.6, relwidth=1)

        # ── Form ──────────────────────────────────────────────────────────────
        form = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=0)
        form.pack(fill="both", expand=True, padx=20, pady=16)
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        def entry(placeholder="", state="normal"):
            def make(p):
                return ctk.CTkEntry(p, height=36, placeholder_text=placeholder,
                                    fg_color=BG, border_color=BORDER,
                                    text_color=TEXT, corner_radius=8, state=state)
            return make

        def combo(values):
            def make(p):
                return ctk.CTkComboBox(p, values=values, height=36,
                                       fg_color=BG, border_color=BORDER,
                                       text_color=TEXT, button_color=GOLD,
                                       button_hover_color=GOLD_HOVER,
                                       dropdown_fg_color=SURFACE,
                                       dropdown_text_color=TEXT,
                                       dropdown_hover_color=BG,
                                       corner_radius=8, state="readonly")
            return make

        def field(label, make_widget, row, col):
            f = ctk.CTkFrame(form, fg_color="transparent")
            f.grid(row=row, column=col,
                   padx=(0 if col == 0 else 8, 8 if col == 0 else 0),
                   pady=6, sticky="ew")
            ctk.CTkLabel(f, text=label, font=ctk.CTkFont(size=11),
                         text_color=TEXT_MUTED, anchor="w").pack(anchor="w", pady=(0, 3))
            w = make_widget(f)
            w.pack(fill="x")
            return w

        plate_state = "disabled" if self.is_edit else "normal"
        self.plate_entry   = field("Plate No",   entry("e.g. ABC 1234", state=plate_state), 0, 0)
        self.engine_entry  = field("Engine No",  entry("e.g. EN-001234"),                   0, 1)
        self.chassis_entry = field("Chassis No", entry("e.g. CH-001234"),                   1, 0)
        self.type_combo    = field("Type",       combo(["A", "A1", "B", "B1", "B2", "C", "D", "BE", "CE"]), 1, 1)
        self.make_entry    = field("Make",       entry("e.g. Toyota"),                       2, 0)
        self.model_entry   = field("Model",      entry("e.g. Vios"),                         2, 1)
        self.year_entry    = field("Year",       entry("e.g. 2022"),                         3, 0)
        self.color_entry   = field("Color",      entry("e.g. White"),                        3, 1)
        self.owner_entry   = field("Owner ID",   entry("Driver ID"),                         4, 0)

        # ── Footer ────────────────────────────────────────────────────────────
        ctk.CTkFrame(self, height=1, fg_color=BORDER).pack(fill="x", padx=20)
        btn_row = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        btn_row.pack(fill="x", padx=20, pady=14)

        ctk.CTkButton(btn_row, text="Cancel", width=110, height=36,
                      fg_color="transparent", hover_color=BORDER,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.destroy
                      ).pack(side="right", padx=(8, 0))

        save_text = "💾  Save Changes" if self.is_edit else "＋  Add Vehicle"
        ctk.CTkButton(btn_row, text=save_text, width=150, height=36,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color=GOLD, corner_radius=8,
                      font=ctk.CTkFont(size=13, weight="bold"),
                      command=self._on_save).pack(side="right")

    def _prefill(self):
        v = self.vehicle
        self.plate_entry.configure(state="normal")
        if v.plate_no:     self.plate_entry.insert(0, v.plate_no)
        self.plate_entry.configure(state="disabled")
        if v.engine_no:    self.engine_entry.insert(0, v.engine_no)
        if v.chassis_no:   self.chassis_entry.insert(0, v.chassis_no)
        if v.vehicle_type: self.type_combo.set(v.vehicle_type)
        if v.make:         self.make_entry.insert(0, v.make)
        if v.model:        self.model_entry.insert(0, v.model)
        if v.year:         self.year_entry.insert(0, str(v.year))
        if v.color:        self.color_entry.insert(0, v.color)
        if v.owner_id:     self.owner_entry.insert(0, str(v.owner_id))

    def _on_save(self):
        plate = self.vehicle.plate_no if self.is_edit else self.plate_entry.get()
        if not plate:
            show_error("Missing", "Plate No is required.")
            return
        try:
            year     = int(self.year_entry.get())  if self.year_entry.get()  else None
            owner_id = int(self.owner_entry.get()) if self.owner_entry.get() else None
        except ValueError:
            show_error("Invalid Number", "Year and Owner ID must be numbers.")
            return

        vehicle = Vehicle(
            plate_no=plate,
            engine_no=self.engine_entry.get() or None,
            chassis_no=self.chassis_entry.get() or None,
            vehicle_type=self.type_combo.get() or None,
            make=self.make_entry.get() or None,
            model=self.model_entry.get() or None,
            year=year,
            color=self.color_entry.get() or None,
            owner_id=owner_id,
        )

        if self.is_edit:
            result = self.vehicle_ctrl.update_vehicle(vehicle)
            msg    = "Vehicle updated! 🚗"
        else:
            result = self.vehicle_ctrl.insert_vehicle(vehicle)
            msg    = "Vehicle added to the roster! 🚘"

        if result is None:
            show_error("Error", "Failed to save vehicle. Check your inputs.")
            return

        show_success("Success", msg)
        if self.on_save:
            self.on_save()
        self.destroy()


# ── Vehicle Tab ───────────────────────────────────────────────────────────────
class VehicleTab:
    def __init__(self, parent: ctk.CTkFrame, vehicle_ctrl: VehicleController):
        self.parent          = parent
        self.vehicle_ctrl    = vehicle_ctrl
        self.selected_plate: str | None = None
        self._row_data:      list       = []
        self._row_frames:    list       = []
        self.build()

    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Search + filter card ──────────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")

        search_row = ctk.CTkFrame(top_card, fg_color="transparent")
        search_row.pack(fill="x", padx=16, pady=(14, 6))
        search_row.columnconfigure(1, weight=1)

        ctk.CTkLabel(search_row, text="Search by Make or Model",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).grid(row=0, column=0, padx=(0, 12), sticky="w")

        self.search_entry = ctk.CTkEntry(
            search_row, height=34, placeholder_text="Toyota, Civic, etc…",
            fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=8)
        self.search_entry.grid(row=0, column=1, sticky="ew", padx=(0, 8))
        self.search_entry.bind("<Return>", lambda e: self.on_search())

        ctk.CTkButton(search_row, text="Search", width=90, height=34,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color="white", corner_radius=8,
                      command=self.on_search).grid(row=0, column=2, padx=(0, 6))
        ctk.CTkButton(search_row, text="Show All", width=90, height=34,
                      fg_color="transparent", hover_color=BG,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.refresh).grid(row=0, column=3)

        filter_row = ctk.CTkFrame(top_card, fg_color=BG, corner_radius=8)
        filter_row.pack(fill="x", padx=16, pady=(0, 14))

        ctk.CTkLabel(filter_row, text="Filter by Owner ID:",
                     font=ctk.CTkFont(size=12), text_color=TEXT_MUTED
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.filter_owner = ctk.CTkEntry(
            filter_row, width=100, height=30, placeholder_text="Driver ID",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT, corner_radius=6)
        self.filter_owner.pack(side="left", padx=(0, 8), pady=8)
        self.filter_owner.bind("<Return>", lambda e: self.on_filter_owner())
        ctk.CTkButton(filter_row, text="Filter", width=70, height=30,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color="white", corner_radius=6,
                      command=self.on_filter_owner).pack(side="left")

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        _section_label(table_card, "VEHICLE RECORDS")

        header = ctk.CTkFrame(table_card, fg_color=BG, corner_radius=6)
        header.pack(fill="x", padx=16, pady=(0, 4))
        for i, (col_name, col_w) in enumerate(COL_SPECS):
            ctk.CTkLabel(header, text=col_name, width=col_w,
                         font=ctk.CTkFont(size=11, weight="bold"),
                         text_color=TEXT_MUTED, anchor="w"
                         ).grid(row=0, column=i, padx=4, pady=8, sticky="w")
        for i, (_, col_w) in enumerate(COL_SPECS):
            header.grid_columnconfigure(i, minsize=col_w)

        self.rows_frame = ctk.CTkScrollableFrame(
            table_card, height=260, fg_color="transparent",
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=TEXT_MUTED)
        self.rows_frame.pack(fill="x", padx=16, pady=(0, 12))

        # ── Action buttons card ───────────────────────────────────────────────
        btn_card = _card(self.parent)
        btn_card.grid(row=2, column=0, padx=20, pady=(4, 20), sticky="ew")

        left_btns = ctk.CTkFrame(btn_card, fg_color="transparent")
        left_btns.pack(side="left", padx=16, pady=12)

        self.btn_add = ctk.CTkButton(
            left_btns, text="＋  Add Vehicle", width=130, height=38,
            fg_color=NAVY, hover_color=NAVY_HOVER,
            text_color=GOLD, corner_radius=8,
            font=ctk.CTkFont(size=13, weight="bold"),
            command=self.on_add)
        self.btn_add.pack(side="left", padx=(0, 8))

        self.btn_edit = ctk.CTkButton(
            left_btns, text="✎  Edit", width=100, height=38,
            fg_color="#9CA3AF", text_color="white", corner_radius=8,
            font=ctk.CTkFont(size=13),
            command=self.on_edit, state="disabled")
        self.btn_edit.pack(side="left", padx=(0, 8))

        self.btn_delete = ctk.CTkButton(
            left_btns, text="✕  Delete", width=100, height=38,
            fg_color="#9CA3AF", text_color="white", corner_radius=8,
            font=ctk.CTkFont(size=13),
            command=self.on_delete, state="disabled")
        self.btn_delete.pack(side="left", padx=(0, 8))

        self.btn_clear = ctk.CTkButton(
            left_btns, text="↺  Clear Selection", width=140, height=38,
            fg_color="transparent", hover_color=BG,
            text_color="#9CA3AF", border_width=1, border_color=BORDER,
            corner_radius=8, font=ctk.CTkFont(size=13),
            command=self.clear_selection, state="disabled")
        self.btn_clear.pack(side="left")

        self.selection_label = ctk.CTkLabel(
            btn_card,
            text="Click a row to select  ·  then Edit or Delete",
            font=ctk.CTkFont(size=11), text_color=TEXT_MUTED)
        self.selection_label.pack(side="right", padx=16)

        self.refresh()

    # ── Button states ─────────────────────────────────────────────────────────
    def _update_buttons(self):
        if self.selected_plate is None:
            self.btn_edit.configure(state="disabled",   fg_color="#9CA3AF")
            self.btn_delete.configure(state="disabled", fg_color="#9CA3AF")
            self.btn_clear.configure(state="disabled",  text_color="#9CA3AF")
            self.selection_label.configure(
                text="Click a row to select  ·  then Edit or Delete",
                text_color=TEXT_MUTED)
        else:
            self.btn_edit.configure(state="normal",   fg_color=BTN_BLUE)
            self.btn_delete.configure(state="normal", fg_color=DANGER)
            self.btn_clear.configure(state="normal",  text_color=TEXT_MUTED)
            v = next((d for d in self._row_data if d.plate_no == self.selected_plate), None)
            label = f"{v.make} {v.model} ({self.selected_plate})" if v and v.make else self.selected_plate
            self.selection_label.configure(text=f"🚗  Selected: {label}", text_color=NAVY)

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, vehicles):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data   = vehicles
        self._row_frames = []
        self.selected_plate = None
        self._update_buttons()

        if not vehicles:
            ctk.CTkLabel(self.rows_frame,
                         text="🚘  No vehicles on record yet.\n    Add one to get started.",
                         font=ctk.CTkFont(size=13), text_color=TEXT_MUTED,
                         justify="center").pack(pady=40)
            return

        for i, v in enumerate(vehicles):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)

            values = [v.plate_no, v.vehicle_type, v.make,
                      v.model, v.year, v.color, v.owner_id]

            for j, (val, (_, col_w)) in enumerate(zip(values, COL_SPECS)):
                if j == 1 and val:  # type badge
                    cell = ctk.CTkFrame(rf, fg_color="transparent", width=col_w)
                    cell.grid(row=0, column=j, padx=4, pady=6, sticky="w")
                    bg_c, fg_c = VTYPE_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                    ctk.CTkLabel(cell, text=str(val),
                                 fg_color=bg_c, text_color=fg_c,
                                 corner_radius=4, padx=8,
                                 font=ctk.CTkFont(size=11, weight="bold"),
                                 height=24).pack(anchor="w")
                else:
                    ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                 width=col_w, font=ctk.CTkFont(size=12),
                                 text_color=TEXT, anchor="w"
                                 ).grid(row=0, column=j, padx=4, pady=8, sticky="w")

            for k, (_, col_w) in enumerate(COL_SPECS):
                rf.grid_columnconfigure(k, minsize=col_w)
            accent = ctk.CTkFrame(rf, width=4, fg_color="transparent", corner_radius=2)
            accent.place(x=0, rely=0, relheight=1)
            self._row_frames.append((rf, accent, i, row_bg))

            def _on_hover(event, row_frame=rf, bg=row_bg, row_idx=i, is_enter=True):
                if self.selected_plate != self._row_data[row_idx].plate_no:
                    row_frame.configure(fg_color=BORDER if is_enter else bg)

            rf.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))
            rf.bind("<Enter>",    lambda e, r=rf, b=row_bg, idx=i: _on_hover(e, r, b, idx, True))
            rf.bind("<Leave>",    lambda e, r=rf, b=row_bg, idx=i: _on_hover(e, r, b, idx, False))
            for child in rf.winfo_children():
                child.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))
                child.bind("<Enter>",    lambda e, r=rf, b=row_bg, idx=i: _on_hover(e, r, b, idx, True))
                child.bind("<Leave>",    lambda e, r=rf, b=row_bg, idx=i: _on_hover(e, r, b, idx, False))

    def _on_row_click(self, idx: int):
        if idx >= len(self._row_data):
            return
        for rf, accent, i, row_bg in self._row_frames:
            rf.configure(fg_color=SURFACE if i % 2 == 0 else "#F8FAFC")
            accent.configure(fg_color="transparent")
        rf, accent, _, _ = self._row_frames[idx]
        rf.configure(fg_color="#EFF6FF")
        accent.configure(fg_color=GOLD)
        self.selected_plate = self._row_data[idx].plate_no
        self._update_buttons()

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def on_add(self):
        VehicleModal(self.parent, self.vehicle_ctrl, on_save=self.refresh)

    def on_edit(self):
        if self.selected_plate is None:
            return
        vehicle = self.vehicle_ctrl.get_vehicle_by_plate(self.selected_plate)
        if vehicle is None:
            show_error("Error", "Could not load vehicle data.")
            return
        VehicleModal(self.parent, self.vehicle_ctrl, vehicle=vehicle, on_save=self.refresh)

    def on_delete(self):
        if self.selected_plate is None:
            return
        v = next((d for d in self._row_data if d.plate_no == self.selected_plate), None)
        label = f"{v.make} {v.model} ({self.selected_plate})" if v and v.make else self.selected_plate
        if not show_confirm("Confirm Delete",
                            f"Delete vehicle {label}?\n\nThis cannot be undone."):
            return
        result = self.vehicle_ctrl.delete_vehicle(self.selected_plate)
        if result is False:
            show_error("Cannot Delete",
                       "This vehicle still has registrations or violations on record. "
                       "Remove those first.")
            return
        if result is None:
            show_error("Error", "Failed to delete vehicle.")
            return
        show_success("Removed 🚘", f"{label} removed from records.")
        self.refresh()

    def clear_selection(self):
        self.selected_plate = None
        self._update_buttons()
        for rf, accent, i, row_bg in self._row_frames:
            rf.configure(fg_color=SURFACE if i % 2 == 0 else "#F8FAFC")
            accent.configure(fg_color="transparent")

    def refresh(self):
        self._render_rows(self.vehicle_ctrl.get_all_vehicles())

    def on_search(self):
        kw = self.search_entry.get().strip()
        if not kw:
            self.refresh()
            return
        self._render_rows(self.vehicle_ctrl.search_by_make_or_model(kw))

    def on_filter_owner(self):
        s = self.filter_owner.get().strip()
        if not s:
            self.refresh()
            return
        try:
            owner_id = int(s)
        except ValueError:
            show_error("Invalid", "Owner ID must be a number.")
            return
        self._render_rows(self.vehicle_ctrl.get_vehicles_by_owner(owner_id))

    def on_row_select(self, event): pass
    def clear_form(self): self.clear_selection()