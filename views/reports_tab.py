import customtkinter as ctk
from datetime import datetime
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.driver_controller import DriverController
from controllers.vehicle_controller import VehicleController
from controllers.registration_controller import RegistrationController
from controllers.violation_controller import ViolationController

# ── Design tokens ─────────────────────────────────────────────────────────────
NAVY        = "#1B2A4A"
NAVY_HOVER  = "#243659"
GOLD        = "#F5A623"
BG          = "#F4F6FA"
SURFACE     = "#FFFFFF"
TEXT        = "#2D3748"
TEXT_MUTED  = "#718096"
BORDER      = "#E2E8F0"
DANGER      = "#E74C3C"
ACCENT_BLUE = "#2563EB"

STATUS_COLORS = {
    "valid":     ("#D1FAE5", "#065F46"),
    "expired":   ("#FEE2E2", "#991B1B"),
    "suspended": ("#FEF3C7", "#92400E"),
    "revoked":   ("#F3F4F6", "#374151"),
    "active":    ("#D1FAE5", "#065F46"),
    "unpaid":    ("#FEE2E2", "#991B1B"),
    "paid":      ("#D1FAE5", "#065F46"),
    "contested": ("#FEF3C7", "#92400E"),
}


def _card(parent, **kw):
    return ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=12,
                        border_width=1, border_color=BORDER, **kw)

def _section_label(parent, text):
    ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=11, weight="bold"),
                 text_color=TEXT_MUTED).pack(anchor="w", padx=16, pady=(14, 2))
    ctk.CTkFrame(parent, height=1, fg_color=BORDER).pack(fill="x", padx=16, pady=(0, 10))

def _input_label(parent, text):
    return ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=12),
                        text_color=TEXT_MUTED)

def _entry(parent, width=160, placeholder=""):
    return ctk.CTkEntry(parent, width=width, height=32, placeholder_text=placeholder,
                        fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=6)

def _combo(parent, values, width=180):
    return ctk.CTkComboBox(parent, values=values, width=width, height=32,
                           fg_color=BG, border_color=BORDER, text_color=TEXT,
                           button_color=GOLD, button_hover_color="#E09515",
                           dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
                           dropdown_hover_color=BG, corner_radius=6, state="readonly")

def _generate_btn(parent, cmd):
    return ctk.CTkButton(parent, text="⚡  Generate", width=120, height=32,
                         fg_color=ACCENT_BLUE, hover_color="#1D4ED8",
                         text_color="white", corner_radius=8,
                         font=ctk.CTkFont(size=13), command=cmd)


def _build_table(parent, col_specs: list[tuple[str, int]]) -> ctk.CTkScrollableFrame:
    """Renders a header row + returns a scrollable frame for data rows."""
    header = ctk.CTkFrame(parent, fg_color=BG, corner_radius=6)
    header.pack(fill="x", padx=16, pady=(0, 4))
    for i, (name, w) in enumerate(col_specs):
        ctk.CTkLabel(header, text=name, width=w,
                     font=ctk.CTkFont(size=11, weight="bold"),
                     text_color=TEXT_MUTED, anchor="w"
                     ).grid(row=0, column=i, padx=4, pady=6, sticky="w")

    rows_frame = ctk.CTkScrollableFrame(
        parent, height=320, fg_color="transparent",
        scrollbar_button_color=BORDER,
        scrollbar_button_hover_color=TEXT_MUTED)
    rows_frame.pack(fill="x", padx=16, pady=(0, 12))
    return rows_frame


def _fill_rows(rows_frame, col_specs, rows, status_col: int | None = None):
    for w in rows_frame.winfo_children():
        w.destroy()
    for i, row in enumerate(rows):
        row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
        rf = ctk.CTkFrame(rows_frame, fg_color=row_bg, corner_radius=6)
        rf.pack(fill="x", pady=1)
        vals = list(row) if not hasattr(row, '__dict__') else [
            getattr(row, attr, None) for attr in [
                f[0].lower().replace(" ", "_") for f in col_specs
            ]
        ]
        # Use raw tuple/list values if available
        if hasattr(row, '_fields') or isinstance(row, (tuple, list)):
            vals = list(row)
        else:
            vals = [getattr(row, a, None) for a in vars(row)]

        for j, ((_, w), val) in enumerate(zip(col_specs, vals)):
            if status_col is not None and j == status_col:
                cell = ctk.CTkFrame(rf, fg_color="transparent", width=w)
                cell.grid(row=0, column=j, padx=4, pady=4, sticky="w")
                bg_c, fg_c = STATUS_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                ctk.CTkLabel(cell, text=str(val) if val else "—",
                             fg_color=bg_c, text_color=fg_c, corner_radius=4,
                             font=ctk.CTkFont(size=11, weight="bold"),
                             width=w - 8, height=22).pack(anchor="w")
            else:
                ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                             width=w, font=ctk.CTkFont(size=12),
                             text_color=TEXT, anchor="w"
                             ).grid(row=0, column=j, padx=4, pady=6, sticky="w")


def _fill_rows_objects(rows_frame, col_specs, objects, attr_names,
                       status_col: int | None = None):
    """Fill rows from a list of model objects given attribute names."""
    for w in rows_frame.winfo_children():
        w.destroy()
    for i, obj in enumerate(objects):
        row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
        rf = ctk.CTkFrame(rows_frame, fg_color=row_bg, corner_radius=6)
        rf.pack(fill="x", pady=1)
        for j, ((_, w), attr) in enumerate(zip(col_specs, attr_names)):
            val = getattr(obj, attr, None)
            if status_col is not None and j == status_col:
                cell = ctk.CTkFrame(rf, fg_color="transparent", width=w)
                cell.grid(row=0, column=j, padx=4, pady=4, sticky="w")
                bg_c, fg_c = STATUS_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                ctk.CTkLabel(cell, text=str(val) if val else "—",
                             fg_color=bg_c, text_color=fg_c, corner_radius=4,
                             font=ctk.CTkFont(size=11, weight="bold"),
                             width=w - 8, height=22).pack(anchor="w")
            else:
                ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                             width=w, font=ctk.CTkFont(size=12),
                             text_color=TEXT, anchor="w"
                             ).grid(row=0, column=j, padx=4, pady=6, sticky="w")


class ReportsTab:
    def __init__(self, parent: ctk.CTkFrame,
                 driver_ctrl: DriverController,
                 vehicle_ctrl: VehicleController,
                 registration_ctrl: RegistrationController,
                 violation_ctrl: ViolationController):
        self.parent            = parent
        self.driver_ctrl       = driver_ctrl
        self.vehicle_ctrl      = vehicle_ctrl
        self.registration_ctrl = registration_ctrl
        self.violation_ctrl    = violation_ctrl
        self._report_frames: dict[str, ctk.CTkFrame] = {}
        self._nav_buttons:   dict[str, ctk.CTkButton] = {}
        self.build()

    def build(self):
        self.parent.columnconfigure(1, weight=1)
        self.parent.rowconfigure(0, weight=1)

        # ── Left sub-nav ──────────────────────────────────────────────────────
        nav = ctk.CTkFrame(self.parent, width=190, fg_color="#EEF2F7",
                           corner_radius=12, border_width=1, border_color=BORDER)
        nav.grid(row=0, column=0, padx=(16, 8), pady=16, sticky="ns")
        nav.grid_propagate(False)
        nav.columnconfigure(0, weight=1)

        ctk.CTkLabel(nav, text="REPORT TYPE",
                     font=ctk.CTkFont(size=10, weight="bold"),
                     text_color=TEXT_MUTED
                     ).grid(row=0, column=0, padx=12, pady=(14, 6), sticky="w")

        reports = [
            ("By License Type",           self._build_by_license_type),
            ("By License Status",         self._build_by_license_status),
            ("By Age Range",              self._build_by_age_range),
            ("By Sex",                    self._build_by_sex),
            ("Expired / Suspended",       self._build_expired_suspended),
            ("Vehicles by Owner",         self._build_vehicles_by_owner),
            ("Expired Registrations",     self._build_expired_registrations),
            ("Violations by Driver",      self._build_violations_by_driver),
            ("Violation Count by Type",   self._build_violation_count_by_type),
            ("Vehicles in Violations",    self._build_vehicles_by_city),
        ]
        for i, (name, builder) in enumerate(reports):
            btn = ctk.CTkButton(
                nav, text=name, anchor="w", height=36,
                font=ctk.CTkFont(size=12),
                fg_color="transparent", text_color=TEXT,
                hover_color="#D8E0EC", corner_radius=8,
                command=lambda n=name, b=builder: self._show_report(n, b),
            )
            btn.grid(row=i + 1, column=0, padx=8, pady=2, sticky="ew")
            self._nav_buttons[name] = btn

        # ── Right content area ────────────────────────────────────────────────
        self.content = ctk.CTkScrollableFrame(
            self.parent, fg_color=BG, corner_radius=0,
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=TEXT_MUTED)
        self.content.grid(row=0, column=1, padx=(0, 16), pady=16, sticky="nsew")
        self.content.columnconfigure(0, weight=1)

        # Default: show first report
        first_name, first_builder = reports[0]
        self._show_report(first_name, first_builder)

    def _show_report(self, name: str, builder):
        for f in self._report_frames.values():
            f.grid_remove()
        if name not in self._report_frames:
            frame = ctk.CTkFrame(self.content, fg_color="transparent")
            frame.grid(row=0, column=0, sticky="nsew")
            frame.columnconfigure(0, weight=1)
            builder(frame)
            self._report_frames[name] = frame
        else:
            self._report_frames[name].grid()
        for k, btn in self._nav_buttons.items():
            btn.configure(fg_color=GOLD if k == name else "transparent",
                          text_color=NAVY if k == name else TEXT)

    # ── Report builders ───────────────────────────────────────────────────────
    def _build_by_license_type(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "DRIVERS BY LICENSE TYPE")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "License Type:").pack(side="left", padx=(0, 8))
        combo = _combo(ctrl_row, ["Student", "Non-Professional", "Professional"], 200)
        combo.pack(side="left", padx=(0, 12))

        col_specs = [("ID",60),("Name",200),("Birthdate",110),
                     ("Sex",50),("License No",130),("Status",110)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["driver_id","full_name","birthdate","sex","license_no","license_status"]

        def generate():
            lt = combo.get()
            if not lt: return
            _fill_rows_objects(rows_f, col_specs,
                               self.driver_ctrl.filter_by_license_type(lt),
                               attrs, status_col=5)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_by_license_status(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "DRIVERS BY LICENSE STATUS")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Status:").pack(side="left", padx=(0, 8))
        combo = _combo(ctrl_row, ["valid","expired","suspended","revoked"], 160)
        combo.pack(side="left", padx=(0, 12))

        col_specs = [("ID",60),("Name",200),("License No",130),
                     ("Type",150),("Status",110),("Expiry",110)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["driver_id","full_name","license_no",
                  "license_type","license_status","license_expiry"]

        def generate():
            s = combo.get()
            if not s: return
            _fill_rows_objects(rows_f, col_specs,
                               self.driver_ctrl.filter_by_license_status(s),
                               attrs, status_col=4)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_by_age_range(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "DRIVERS BY AGE RANGE")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Min Age:").pack(side="left", padx=(0, 6))
        min_e = _entry(ctrl_row, 70, "e.g. 18"); min_e.pack(side="left", padx=(0, 12))
        _input_label(ctrl_row, "Max Age:").pack(side="left", padx=(0, 6))
        max_e = _entry(ctrl_row, 70, "e.g. 60"); max_e.pack(side="left", padx=(0, 12))

        col_specs = [("ID",60),("Name",200),("Birthdate",110),
                     ("Sex",50),("Type",150),("Status",110)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["driver_id","full_name","birthdate","sex","license_type","license_status"]

        def generate():
            try:
                mn, mx = int(min_e.get()), int(max_e.get())
            except ValueError:
                show_error("Invalid", "Min and Max age must be integers."); return
            _fill_rows_objects(rows_f, col_specs,
                               self.driver_ctrl.filter_by_age_and_sex(mn, mx),
                               attrs, status_col=5)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_by_sex(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "DRIVERS BY SEX")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Sex:").pack(side="left", padx=(0, 8))
        combo = _combo(ctrl_row, ["M", "F"], 100)
        combo.pack(side="left", padx=(0, 12))

        col_specs = [("ID",60),("Name",200),("Birthdate",110),
                     ("Sex",50),("Type",150),("Status",110)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["driver_id","full_name","birthdate","sex","license_type","license_status"]

        def generate():
            s = combo.get()
            if not s: return
            _fill_rows_objects(rows_f, col_specs,
                               self.driver_ctrl.filter_by_age_and_sex(0, 200, s),
                               attrs, status_col=5)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_expired_suspended(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "EXPIRED / SUSPENDED LICENSES")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))

        col_specs = [("ID",60),("Name",200),("License No",130),
                     ("Type",150),("Status",110),("Expiry",110)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["driver_id","full_name","license_no",
                  "license_type","license_status","license_expiry"]

        def generate():
            expired   = self.driver_ctrl.filter_by_license_status("expired")
            suspended = self.driver_ctrl.filter_by_license_status("suspended")
            _fill_rows_objects(rows_f, col_specs, expired + suspended, attrs, status_col=4)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_vehicles_by_owner(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "VEHICLES BY OWNER")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Driver ID:").pack(side="left", padx=(0, 8))
        driver_e = _entry(ctrl_row, 100, "Driver ID"); driver_e.pack(side="left", padx=(0, 12))

        col_specs = [("Plate No",100),("Type",110),("Make",120),
                     ("Model",120),("Year",70),("Color",100)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["plate_no","vehicle_type","make","model","year","color"]

        def generate():
            try: owner_id = int(driver_e.get())
            except ValueError:
                show_error("Invalid", "Driver ID must be a number."); return
            _fill_rows_objects(rows_f, col_specs,
                               self.vehicle_ctrl.get_vehicles_by_owner(owner_id), attrs)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_expired_registrations(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "EXPIRED REGISTRATIONS")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "As of:").pack(side="left", padx=(0, 8))
        date_e = _entry(ctrl_row, 140, "YYYY-MM-DD"); date_e.pack(side="left", padx=(0, 12))

        col_specs = [("Reg No",70),("Plate No",110),("Make",110),
                     ("Model",110),("Year",70),("Registered",120),
                     ("Expiry",120),("Status",110)]
        rows_f = _build_table(card, col_specs)

        def generate():
            try: as_of = datetime.strptime(date_e.get(), "%Y-%m-%d").date()
            except ValueError:
                show_error("Invalid Date", "Use YYYY-MM-DD format."); return
            raw = self.registration_ctrl.get_expired_as_of(as_of)
            for w in rows_f.winfo_children(): w.destroy()
            for i, row in enumerate(raw):
                row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
                rf = ctk.CTkFrame(rows_f, fg_color=row_bg, corner_radius=6)
                rf.pack(fill="x", pady=1)
                for j, ((_, w), val) in enumerate(zip(col_specs, row)):
                    if j == 7:
                        cell = ctk.CTkFrame(rf, fg_color="transparent", width=w)
                        cell.grid(row=0, column=j, padx=4, pady=4, sticky="w")
                        bg_c, fg_c = STATUS_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                        ctk.CTkLabel(cell, text=str(val) if val else "—",
                                     fg_color=bg_c, text_color=fg_c, corner_radius=4,
                                     font=ctk.CTkFont(size=11, weight="bold"),
                                     width=w-8, height=22).pack(anchor="w")
                    else:
                        ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                     width=w, font=ctk.CTkFont(size=12),
                                     text_color=TEXT, anchor="w"
                                     ).grid(row=0, column=j, padx=4, pady=6, sticky="w")
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_violations_by_driver(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "VIOLATIONS BY DRIVER")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Driver ID:").pack(side="left", padx=(0, 6))
        driver_e = _entry(ctrl_row, 90, "ID"); driver_e.pack(side="left", padx=(0, 12))
        _input_label(ctrl_row, "From:").pack(side="left", padx=(0, 6))
        start_e  = _entry(ctrl_row, 120, "YYYY-MM-DD"); start_e.pack(side="left", padx=(0, 12))
        _input_label(ctrl_row, "To:").pack(side="left", padx=(0, 6))
        end_e    = _entry(ctrl_row, 120, "YYYY-MM-DD"); end_e.pack(side="left", padx=(0, 12))

        col_specs = [("ID",55),("Plate",90),("Type",140),("Date",100),
                     ("Location",120),("City",90),("Fine",80),("Status",100)]
        rows_f = _build_table(card, col_specs)
        attrs  = ["violation_id","plate_no","violation_type","violation_date",
                  "location","city","fine_amount","status"]

        def generate():
            try:
                did   = int(driver_e.get())
                start = datetime.strptime(start_e.get(), "%Y-%m-%d").date()
                end   = datetime.strptime(end_e.get(),   "%Y-%m-%d").date()
            except ValueError:
                show_error("Invalid", "Check Driver ID and date format (YYYY-MM-DD)."); return
            _fill_rows_objects(rows_f, col_specs,
                               self.violation_ctrl.get_by_driver_in_date_range(did, start, end),
                               attrs, status_col=7)
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_violation_count_by_type(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "VIOLATION COUNT BY TYPE")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "Year:").pack(side="left", padx=(0, 8))
        year_e = _entry(ctrl_row, 100, "e.g. 2024"); year_e.pack(side="left", padx=(0, 12))

        col_specs = [("Violation Type", 320), ("Count", 100)]
        rows_f = _build_table(card, col_specs)

        def generate():
            try: year = int(year_e.get())
            except ValueError:
                show_error("Invalid", "Year must be a number."); return
            raw = self.violation_ctrl.get_count_by_type_for_year(year)
            for w in rows_f.winfo_children(): w.destroy()
            for i, row in enumerate(raw):
                row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
                rf = ctk.CTkFrame(rows_f, fg_color=row_bg, corner_radius=6)
                rf.pack(fill="x", pady=1)
                for j, ((_, w), val) in enumerate(zip(col_specs, row)):
                    ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                 width=w, font=ctk.CTkFont(size=12),
                                 text_color=TEXT, anchor="w"
                                 ).grid(row=0, column=j, padx=4, pady=6, sticky="w")
        _generate_btn(ctrl_row, generate).pack(side="left")

    def _build_vehicles_by_city(self, parent):
        card = _card(parent)
        card.grid(row=0, column=0, pady=(0, 12), sticky="ew")
        _section_label(card, "VEHICLES IN VIOLATIONS BY CITY")

        ctrl_row = ctk.CTkFrame(card, fg_color="transparent")
        ctrl_row.pack(fill="x", padx=16, pady=(0, 12))
        _input_label(ctrl_row, "City:").pack(side="left", padx=(0, 8))
        city_e = _entry(ctrl_row, 200, "e.g. Cebu City"); city_e.pack(side="left", padx=(0, 12))

        col_specs = [("Plate No",110),("Make",120),("Model",120),
                     ("Year",70),("Color",110),("Type",110)]
        rows_f = _build_table(card, col_specs)

        def generate():
            city = city_e.get().strip()
            if not city: return
            raw = self.violation_ctrl.get_vehicles_by_city(city)
            for w in rows_f.winfo_children(): w.destroy()
            for i, row in enumerate(raw):
                row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
                rf = ctk.CTkFrame(rows_f, fg_color=row_bg, corner_radius=6)
                rf.pack(fill="x", pady=1)
                for j, ((_, w), val) in enumerate(zip(col_specs, row)):
                    ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                 width=w, font=ctk.CTkFont(size=12),
                                 text_color=TEXT, anchor="w"
                                 ).grid(row=0, column=j, padx=4, pady=6, sticky="w")
        _generate_btn(ctrl_row, generate).pack(side="left")