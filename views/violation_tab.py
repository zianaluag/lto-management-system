import customtkinter as ctk
from datetime import datetime
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.violation_controller import ViolationController
from models.violation import Violation

# ── Design tokens ─────────────────────────────────────────────────────────────
NAVY       = "#1B2A4A"
GOLD       = "#F5A623"
BG         = "#F4F6FA"
SURFACE    = "#FFFFFF"
TEXT       = "#2D3748"
TEXT_MUTED = "#718096"
BORDER     = "#E2E8F0"
DANGER     = "#E74C3C"

STATUS_COLORS = {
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


class ViolationTab:
    def __init__(self, parent: ctk.CTkFrame, violation_ctrl: ViolationController):
        self.parent        = parent
        self.violation_ctrl = violation_ctrl
        self.selected_id: int | None = None
        self._row_data: list         = []
        self.build()

    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Filter card ───────────────────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")

        filter_row = ctk.CTkFrame(top_card, fg_color="transparent")
        filter_row.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(filter_row, text="Filter by Driver",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).pack(side="left")

        self.filter_driver = ctk.CTkEntry(
            filter_row, width=120, height=32,
            placeholder_text="Driver ID…",
            fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=6)
        self.filter_driver.pack(side="left", padx=(16, 6))
        self.filter_driver.bind("<Return>", lambda e: self.on_filter_driver())

        ctk.CTkButton(filter_row, text="Filter", width=70, height=32,
                      fg_color=NAVY, hover_color="#243659",
                      text_color="white", corner_radius=6,
                      command=self.on_filter_driver).pack(side="left", padx=4)
        ctk.CTkButton(filter_row, text="Show All", width=80, height=32,
                      fg_color="transparent", hover_color=BG,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=6, command=self.refresh).pack(side="left", padx=4)

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        _section_label(table_card, "VIOLATION RECORDS")

        col_specs = [
            ("ID",      45), ("Driver",  60), ("Plate",   80),
            ("Type",   130), ("Date",    90), ("Location",110),
            ("City",    80), ("Fine",    75), ("Status",  100),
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
        _section_label(form_card, "VIOLATION DETAILS")

        fg = ctk.CTkFrame(form_card, fg_color="transparent")
        fg.pack(fill="x", padx=8, pady=(0, 4))
        for c in range(4):
            fg.columnconfigure(c, weight=1 if c % 2 else 0)

        _label(fg, "Driver ID:",           0, 0); self.driver_id_entry = _entry(fg, 0, 1,  90)
        _label(fg, "Plate No:",            0, 2); self.plate_entry     = _entry(fg, 0, 3, 150)
        _label(fg, "Type:",                1, 0); self.type_entry      = _entry(fg, 1, 1, 220)
        _label(fg, "Date (YYYY-MM-DD):",   1, 2); self.date_entry      = _entry(fg, 1, 3, 150)
        _label(fg, "Location:",            2, 0); self.location_entry  = _entry(fg, 2, 1, 220)
        _label(fg, "City:",                2, 2); self.city_entry      = _entry(fg, 2, 3, 150)
        _label(fg, "Fine Amount:",         3, 0); self.fine_entry      = _entry(fg, 3, 1, 130)
        _label(fg, "Officer:",             3, 2); self.officer_entry   = _entry(fg, 3, 3, 190)
        _label(fg, "Status:",              4, 0)
        self.status_entry = _combo(fg, ["unpaid", "paid", "contested"], 4, 1, 160)

        # ── Buttons ───────────────────────────────────────────────────────────
        btn_frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        btn_frame.grid(row=3, column=0, padx=20, pady=(4, 20), sticky="w")
        for label, bg, hover, cmd in [
            ("＋  Add",          NAVY,          "#243659", self.on_add),
            ("✎  Update Status", "#2563EB",     "#1D4ED8", self.on_update_status),
            ("✕  Delete",        DANGER,        "#C0392B", self.on_delete),
            ("↺  Clear",         "transparent", "#E2E8F0", self.clear_form),
        ]:
            is_outline = bg == "transparent"
            ctk.CTkButton(btn_frame, text=label,
                          width=140 if "Update" in label else 110,
                          height=36, fg_color=bg, hover_color=hover,
                          text_color=TEXT if is_outline else "white",
                          border_width=1 if is_outline else 0,
                          border_color=BORDER, corner_radius=8,
                          font=ctk.CTkFont(size=13), command=cmd
                          ).pack(side="left", padx=(0, 8))

        self.refresh()

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, violations):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data = violations
        for i, v in enumerate(violations):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)
            values = [v.violation_id, v.driver_id, v.plate_no, v.violation_type,
                      v.violation_date, v.location, v.city, v.fine_amount, v.status]
            for j, (val, (_, w)) in enumerate(zip(values, self._col_specs)):
                if j == 8:  # status badge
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
            rf.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))
            for child in rf.winfo_children():
                child.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))

    def _on_row_click(self, idx):
        if idx >= len(self._row_data):
            return
        v = self._row_data[idx]
        self.clear_form()
        self.selected_id = v.violation_id
        if v.driver_id:      self.driver_id_entry.insert(0, str(v.driver_id))
        if v.plate_no:       self.plate_entry.insert(0, v.plate_no)
        if v.violation_type: self.type_entry.insert(0, v.violation_type)
        if v.violation_date: self.date_entry.insert(0, str(v.violation_date))
        if v.location:       self.location_entry.insert(0, v.location)
        if v.city:           self.city_entry.insert(0, v.city)
        if v.fine_amount:    self.fine_entry.insert(0, str(v.fine_amount))
        if v.status:         self.status_entry.set(v.status)

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def refresh(self):
        self._render_rows(self.violation_ctrl.get_all_violations())

    def on_add(self):
        try:
            driver_id = int(self.driver_id_entry.get()) if self.driver_id_entry.get() else None
            fine      = float(self.fine_entry.get())    if self.fine_entry.get()      else None
        except ValueError:
            show_error("Invalid Number", "Driver ID must be an integer, fine must be a number."); return
        try:
            viol_date = datetime.strptime(self.date_entry.get(), "%Y-%m-%d").date() if self.date_entry.get() else None
        except ValueError:
            show_error("Invalid Date", "Date must be in YYYY-MM-DD format."); return
        viol = Violation(
            violation_id=0, driver_id=driver_id,
            plate_no=self.plate_entry.get() or None,
            violation_type=self.type_entry.get() or None,
            violation_date=viol_date,
            location=self.location_entry.get() or None,
            city=self.city_entry.get() or None,
            fine_amount=fine,
            officer=self.officer_entry.get() or None,
            status=self.status_entry.get() or "unpaid",
        )
        if self.violation_ctrl.insert_violation(viol) is None:
            show_error("Failed to add violation."); return
        show_success("Violation added.")
        self.refresh(); self.clear_form()

    def on_update_status(self):
        if self.selected_id is None:
            show_warning("Select a violation to update."); return
        status = self.status_entry.get()
        if not status:
            show_error("Missing", "Pick a status from the dropdown."); return
        if self.violation_ctrl.update_status(self.selected_id, status) is None:
            show_error("Failed to update status."); return
        show_success("Status updated.")
        self.refresh(); self.clear_form()

    def on_delete(self):
        if self.selected_id is None:
            show_warning("Select a violation to delete."); return
        if not show_confirm("Delete this violation?"): return
        if self.violation_ctrl.delete_violation(self.selected_id) is None:
            show_error("Failed to delete violation."); return
        show_success("Violation deleted.")
        self.refresh(); self.clear_form()

    def on_filter_driver(self):
        s = self.filter_driver.get().strip()
        if not s: self.refresh(); return
        try:
            driver_id = int(s)
        except ValueError:
            show_error("Invalid", "Driver ID must be a number."); return
        self._render_rows(self.violation_ctrl.get_by_driver(driver_id))

    def clear_form(self):
        for e in [self.driver_id_entry, self.plate_entry, self.type_entry,
                  self.date_entry, self.location_entry, self.city_entry,
                  self.fine_entry, self.officer_entry]:
            e.delete(0, "end")
        self.status_entry.set("")
        self.selected_id = None

    def on_row_select(self, event): pass