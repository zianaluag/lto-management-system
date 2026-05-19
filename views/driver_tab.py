import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox

from controllers.driver_controller import DriverController
from models.driver import Driver

# ── Design tokens (must match main_window.py) ────────────────────────────────
NAVY       = "#1B2A4A"
GOLD       = "#F5A623"
BG         = "#F4F6FA"
SURFACE    = "#FFFFFF"
TEXT       = "#2D3748"
TEXT_MUTED = "#718096"
BORDER     = "#E2E8F0"
SUCCESS    = "#2ECC71"
DANGER     = "#E74C3C"
WARNING    = "#F39C12"

STATUS_COLORS = {
    "valid":     ("#D1FAE5", "#065F46"),
    "expired":   ("#FEE2E2", "#991B1B"),
    "suspended": ("#FEF3C7", "#92400E"),
    "revoked":   ("#F3F4F6", "#374151"),
}


def _card(parent, **kwargs) -> ctk.CTkFrame:
    """Reusable white card with subtle shadow effect."""
    return ctk.CTkFrame(
        parent,
        fg_color=SURFACE,
        corner_radius=12,
        border_width=1,
        border_color=BORDER,
        **kwargs,
    )


def _section_label(parent, text: str):
    ctk.CTkLabel(
        parent,
        text=text,
        font=ctk.CTkFont(size=11, weight="bold"),
        text_color=TEXT_MUTED,
    ).pack(anchor="w", padx=16, pady=(14, 2))
    ctk.CTkFrame(parent, height=1, fg_color=BORDER).pack(fill="x", padx=16, pady=(0, 10))


def _label(parent, text: str, row: int, col: int):
    ctk.CTkLabel(
        parent,
        text=text,
        font=ctk.CTkFont(size=12),
        text_color=TEXT_MUTED,
        anchor="e",
    ).grid(row=row, column=col, padx=(12, 4), pady=6, sticky="e")


def _entry(parent, row: int, col: int, width: int = 200, **kwargs) -> ctk.CTkEntry:
    e = ctk.CTkEntry(
        parent,
        width=width,
        height=32,
        fg_color=BG,
        border_color=BORDER,
        text_color=TEXT,
        corner_radius=6,
        **kwargs,
    )
    e.grid(row=row, column=col, padx=(0, 12), pady=6, sticky="w")
    return e


def _combo(parent, values, row: int, col: int, width: int = 180) -> ctk.CTkComboBox:
    c = ctk.CTkComboBox(
        parent,
        values=values,
        width=width,
        height=32,
        fg_color=BG,
        border_color=BORDER,
        text_color=TEXT,
        button_color=GOLD,
        button_hover_color="#E09515",
        dropdown_fg_color=SURFACE,
        dropdown_text_color=TEXT,
        dropdown_hover_color=BG,
        corner_radius=6,
        state="readonly",
    )
    c.grid(row=row, column=col, padx=(0, 12), pady=6, sticky="w")
    return c


class DriverTab:
    driver_ctrl: DriverController

    def __init__(self, parent: ctk.CTkFrame, driver_ctrl: DriverController):
        self.parent      = parent
        self.driver_ctrl = driver_ctrl
        self.selected_id: int | None = None
        self.build()

    # ─────────────────────────────────────────────────────────────────────────
    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── 1. Search + filter card ──────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")
        top_card.columnconfigure(1, weight=1)

        # Search row
        search_row = ctk.CTkFrame(top_card, fg_color="transparent")
        search_row.pack(fill="x", padx=16, pady=(14, 6))

        ctk.CTkLabel(
            search_row,
            text="Search by Name",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=TEXT,
        ).pack(side="left")

        self.search_entry = ctk.CTkEntry(
            search_row, width=260, height=32,
            placeholder_text="Type a name…",
            fg_color=BG, border_color=BORDER,
            text_color=TEXT, corner_radius=6,
        )
        self.search_entry.pack(side="left", padx=(16, 6))
        self.search_entry.bind("<Return>", lambda e: self.on_search())

        ctk.CTkButton(
            search_row, text="Search", width=80, height=32,
            fg_color=NAVY, hover_color="#243659",
            text_color="white", corner_radius=6,
            command=self.on_search,
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            search_row, text="Show All", width=80, height=32,
            fg_color="transparent", hover_color=BG,
            text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
            corner_radius=6, command=self.refresh,
        ).pack(side="left", padx=4)

        # Filter row
        filter_row = ctk.CTkFrame(top_card, fg_color=BG, corner_radius=8)
        filter_row.pack(fill="x", padx=16, pady=(0, 14))

        ctk.CTkLabel(
            filter_row,
            text="License Type:",
            font=ctk.CTkFont(size=12),
            text_color=TEXT_MUTED,
        ).pack(side="left", padx=(12, 4), pady=8)

        self.filter_type = ctk.CTkComboBox(
            filter_row,
            values=["All", "Student", "Non-Professional", "Professional"],
            width=160, height=30, state="readonly",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT,
            button_color=GOLD, button_hover_color="#E09515",
            dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
            corner_radius=6,
            command=self._on_filter_change,
        )
        self.filter_type.set("All")
        self.filter_type.pack(side="left", padx=(0, 16), pady=8)

        ctk.CTkLabel(
            filter_row,
            text="Status:",
            font=ctk.CTkFont(size=12),
            text_color=TEXT_MUTED,
        ).pack(side="left", padx=(0, 4))

        self.filter_status = ctk.CTkComboBox(
            filter_row,
            values=["All", "valid", "expired", "suspended", "revoked"],
            width=140, height=30, state="readonly",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT,
            button_color=GOLD, button_hover_color="#E09515",
            dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
            corner_radius=6,
            command=self._on_filter_change,
        )
        self.filter_status.set("All")
        self.filter_status.pack(side="left", pady=8)

        # ── 2. Table card ─────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")

        _section_label(table_card, "DRIVER RECORDS")

        # Header row
        col_specs = [
            ("ID",         40),
            ("Full Name",  200),
            ("Birthdate",  100),
            ("Sex",        40),
            ("License No", 130),
            ("Type",       150),
            ("Status",     100),
        ]
        header_frame = ctk.CTkFrame(table_card, fg_color=BG, corner_radius=6)
        header_frame.pack(fill="x", padx=16, pady=(0, 4))
        for i, (col_name, col_w) in enumerate(col_specs):
            ctk.CTkLabel(
                header_frame,
                text=col_name,
                width=col_w,
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color=TEXT_MUTED,
                anchor="w",
            ).grid(row=0, column=i, padx=4, pady=6, sticky="w")

        # Scrollable rows container
        self.rows_frame = ctk.CTkScrollableFrame(
            table_card, height=220, fg_color="transparent",
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=TEXT_MUTED,
        )
        self.rows_frame.pack(fill="x", padx=16, pady=(0, 12))
        self._col_specs   = col_specs
        self._row_widgets: list[dict] = []
        self._row_data:    list       = []

        # ── 3. Details form card ──────────────────────────────────────────────
        form_card = _card(self.parent)
        form_card.grid(row=2, column=0, padx=20, pady=8, sticky="ew")

        _section_label(form_card, "DRIVER DETAILS")

        form_grid = ctk.CTkFrame(form_card, fg_color="transparent")
        form_grid.pack(fill="x", padx=8, pady=(0, 4))
        for c in range(4):
            form_grid.columnconfigure(c, weight=1 if c % 2 else 0)

        _label(form_grid, "Full Name:",           0, 0)
        self.name_entry = _entry(form_grid,        0, 1, width=220)

        _label(form_grid, "Birthdate (YYYY-MM-DD):", 0, 2)
        self.birthdate_entry = _entry(form_grid,   0, 3, width=140)

        _label(form_grid, "Sex:",                 1, 0)
        self.sex_entry = _combo(form_grid, ["M", "F"], 1, 1, width=80)

        _label(form_grid, "Address:",             1, 2)
        self.address_entry = _entry(form_grid,    1, 3, width=220)

        _label(form_grid, "License No:",          2, 0)
        self.license_no_entry = _entry(form_grid, 2, 1, width=160)

        _label(form_grid, "License Type:",        2, 2)
        self.license_type_entry = _combo(
            form_grid,
            ["Student", "Non-Professional", "Professional"],
            2, 3, width=180,
        )

        _label(form_grid, "License Status:",      3, 0)
        self.license_status_entry = _combo(
            form_grid,
            ["valid", "expired", "suspended", "revoked"],
            3, 1, width=160,
        )

        _label(form_grid, "Issued (YYYY-MM-DD):", 3, 2)
        self.issued_entry = _entry(form_grid,     3, 3, width=140)

        _label(form_grid, "Expiry (YYYY-MM-DD):", 4, 0)
        self.expiry_entry = _entry(form_grid,     4, 1, width=140)

        # ── 4. Action buttons ─────────────────────────────────────────────────
        btn_card = ctk.CTkFrame(self.parent, fg_color="transparent")
        btn_card.grid(row=3, column=0, padx=20, pady=(4, 20), sticky="w")

        btn_specs = [
            ("＋  Add",    NAVY,        "#243659", self.on_add),
            ("✎  Edit",   "#2563EB",   "#1D4ED8", self.on_edit),
            ("✕  Delete",  DANGER,      "#C0392B", self.on_delete),
            ("↺  Clear",   "transparent","#E2E8F0", self.clear_form),
        ]
        for label, bg, hover, cmd in btn_specs:
            is_outline = bg == "transparent"
            ctk.CTkButton(
                btn_card,
                text=label,
                width=110, height=36,
                fg_color=bg,
                hover_color=hover,
                text_color=TEXT if is_outline else "white",
                border_width=1 if is_outline else 0,
                border_color=BORDER,
                corner_radius=8,
                font=ctk.CTkFont(size=13),
                command=cmd,
            ).pack(side="left", padx=(0, 8))

        self.refresh()

    # ── Helpers ───────────────────────────────────────────────────────────────
    def _status_badge(self, parent, status: str) -> ctk.CTkLabel:
        bg, fg = STATUS_COLORS.get(status, ("#F3F4F6", "#374151"))
        return ctk.CTkLabel(
            parent,
            text=status,
            fg_color=bg,
            text_color=fg,
            corner_radius=4,
            font=ctk.CTkFont(size=11, weight="bold"),
            width=80, height=22,
        )

    def _render_rows(self, drivers):
        # Clear previous rows
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data = drivers

        for i, d in enumerate(drivers):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            row_frame = ctk.CTkFrame(
                self.rows_frame,
                fg_color=row_bg,
                corner_radius=6,
                cursor="hand2",
            )
            row_frame.pack(fill="x", pady=1)

            values = [
                d.driver_id, d.full_name, d.birthdate,
                d.sex, d.license_no, d.license_type, d.license_status,
            ]
            for j, (val, (_, w)) in enumerate(zip(values, self._col_specs)):
                if j == 6:  # status column — badge
                    cell = ctk.CTkFrame(row_frame, fg_color="transparent", width=w)
                    cell.grid(row=0, column=j, padx=4, pady=4, sticky="w")
                    self._status_badge(cell, str(val)).pack(anchor="w")
                else:
                    ctk.CTkLabel(
                        row_frame,
                        text=str(val) if val is not None else "—",
                        width=w,
                        font=ctk.CTkFont(size=12),
                        text_color=TEXT,
                        anchor="w",
                    ).grid(row=0, column=j, padx=4, pady=6, sticky="w")

            row_frame.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))
            for child in row_frame.winfo_children():
                child.bind("<Button-1>", lambda e, idx=i: self._on_row_click(idx))

    def _on_row_click(self, idx: int):
        if idx >= len(self._row_data):
            return
        d = self.driver_ctrl.get_driver_by_id(self._row_data[idx].driver_id)
        if d is None:
            return
        self.selected_id = d.driver_id
        self.clear_form()
        self.selected_id = d.driver_id
        if d.full_name:       self.name_entry.insert(0, d.full_name)
        if d.birthdate:       self.birthdate_entry.insert(0, str(d.birthdate))
        if d.sex:             self.sex_entry.set(d.sex)
        if d.address:         self.address_entry.insert(0, d.address)
        if d.license_no:      self.license_no_entry.insert(0, d.license_no)
        if d.license_type:    self.license_type_entry.set(d.license_type)
        if d.license_status:  self.license_status_entry.set(d.license_status)
        if d.license_issued:  self.issued_entry.insert(0, str(d.license_issued))
        if d.license_expiry:  self.expiry_entry.insert(0, str(d.license_expiry))

    def _on_filter_change(self, _=None):
        self.on_filter()

    # ── CRUD & refresh ────────────────────────────────────────────────────────
    def refresh(self):
        drivers = self.driver_ctrl.get_all_drivers()
        self._render_rows(drivers)

    def on_add(self):
        try:
            birthdate = datetime.strptime(self.birthdate_entry.get(), "%Y-%m-%d").date() if self.birthdate_entry.get() else None
            issued    = datetime.strptime(self.issued_entry.get(),    "%Y-%m-%d").date() if self.issued_entry.get()    else None
            expiry    = datetime.strptime(self.expiry_entry.get(),    "%Y-%m-%d").date() if self.expiry_entry.get()    else None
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
        self.name_entry.delete(0, "end")
        self.birthdate_entry.delete(0, "end")
        self.sex_entry.set("")
        self.address_entry.delete(0, "end")
        self.license_no_entry.delete(0, "end")
        self.license_type_entry.set("")
        self.license_status_entry.set("")
        self.issued_entry.delete(0, "end")
        self.expiry_entry.delete(0, "end")
        self.selected_id = None

    def on_edit(self):
        if self.selected_id is None:
            messagebox.showwarning("No Selection", "Select a driver to edit.")
            return
        try:
            birthdate = datetime.strptime(self.birthdate_entry.get(), "%Y-%m-%d").date() if self.birthdate_entry.get() else None
            issued    = datetime.strptime(self.issued_entry.get(),    "%Y-%m-%d").date() if self.issued_entry.get()    else None
            expiry    = datetime.strptime(self.expiry_entry.get(),    "%Y-%m-%d").date() if self.expiry_entry.get()    else None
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
        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this driver?"):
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
        self._render_rows(drivers)

    def on_filter(self):
        license_type   = self.filter_type.get()
        license_status = self.filter_status.get()
        if license_type != "All":
            drivers = self.driver_ctrl.filter_by_license_type(license_type)
        elif license_status != "All":
            drivers = self.driver_ctrl.filter_by_license_status(license_status)
        else:
            self.refresh()
            return
        self._render_rows(drivers)

    # Legacy ttk binding kept for compatibility
    def on_row_select(self, event):
        pass