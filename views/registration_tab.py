import customtkinter as ctk
from datetime import datetime
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.registration_controller import RegistrationController
from models.registration import Registration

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
    "active":    ("#D1FAE5", "#065F46"),
    "expired":   ("#FEE2E2", "#991B1B"),
    "suspended": ("#FEF3C7", "#92400E"),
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


class RegistrationTab:
    def __init__(self, parent: ctk.CTkFrame, registration_ctrl: RegistrationController):
        self.parent            = parent
        self.registration_ctrl = registration_ctrl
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

        ctk.CTkLabel(filter_row, text="Filter by Vehicle",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).pack(side="left")

        self.filter_plate = ctk.CTkEntry(
            filter_row, width=160, height=32,
            placeholder_text="Plate No…",
            fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=6)
        self.filter_plate.pack(side="left", padx=(16, 6))
        self.filter_plate.bind("<Return>", lambda e: self.on_filter_plate())

        ctk.CTkButton(filter_row, text="Show History", width=110, height=32,
                      fg_color=NAVY, hover_color="#243659",
                      text_color="white", corner_radius=6,
                      command=self.on_filter_plate).pack(side="left", padx=4)
        ctk.CTkButton(filter_row, text="Show All", width=80, height=32,
                      fg_color="transparent", hover_color=BG,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=6, command=self.refresh).pack(side="left", padx=4)

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        _section_label(table_card, "REGISTRATION RECORDS")

        col_specs = [
            ("Reg No",    70), ("Plate No",  120),
            ("Registered",130), ("Expires",  130), ("Status", 110),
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
        _section_label(form_card, "REGISTRATION DETAILS")

        fg = ctk.CTkFrame(form_card, fg_color="transparent")
        fg.pack(fill="x", padx=8, pady=(0, 4))
        for c in range(4):
            fg.columnconfigure(c, weight=1 if c % 2 else 0)

        _label(fg, "Plate No:",                  0, 0)
        self.plate_entry    = _entry(fg, 0, 1, 160)
        _label(fg, "Status:",                    0, 2)
        self.status_entry   = _combo(fg, ["active", "expired", "suspended"], 0, 3, 160)
        _label(fg, "Registered (YYYY-MM-DD):",   1, 0)
        self.reg_date_entry = _entry(fg, 1, 1, 150)
        _label(fg, "Expires (YYYY-MM-DD):",      1, 2)
        self.exp_date_entry = _entry(fg, 1, 3, 150)

        # ── Buttons ───────────────────────────────────────────────────────────
        btn_frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        btn_frame.grid(row=3, column=0, padx=20, pady=(4, 20), sticky="w")
        for label, bg, hover, cmd in [
            ("＋  Add",   NAVY,          "#243659", self.on_add),
            ("✎  Edit",  "#2563EB",     "#1D4ED8", self.on_edit),
            ("✕  Delete", DANGER,        "#C0392B", self.on_delete),
            ("↺  Clear",  "transparent", "#E2E8F0", self.clear_form),
        ]:
            is_outline = bg == "transparent"
            ctk.CTkButton(btn_frame, text=label, width=110, height=36,
                          fg_color=bg, hover_color=hover,
                          text_color=TEXT if is_outline else "white",
                          border_width=1 if is_outline else 0,
                          border_color=BORDER, corner_radius=8,
                          font=ctk.CTkFont(size=13), command=cmd
                          ).pack(side="left", padx=(0, 8))

        self.refresh()

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, regs):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data = regs
        for i, r in enumerate(regs):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)
            values = [r.registration_no, r.plate_no,
                      r.registration_date, r.expiry_date, r.status]
            for j, (val, (_, w)) in enumerate(zip(values, self._col_specs)):
                if j == 4:  # status badge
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
        r = self._row_data[idx]
        self.clear_form()
        self.selected_id = r.registration_no
        if r.plate_no:           self.plate_entry.insert(0, r.plate_no)
        if r.registration_date:  self.reg_date_entry.insert(0, str(r.registration_date))
        if r.expiry_date:        self.exp_date_entry.insert(0, str(r.expiry_date))
        if r.status:             self.status_entry.set(r.status)

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def refresh(self):
        self._render_rows(self.registration_ctrl.get_all_registrations())

    def on_add(self):
        try:
            reg_date = datetime.strptime(self.reg_date_entry.get(), "%Y-%m-%d").date() if self.reg_date_entry.get() else None
            exp_date = datetime.strptime(self.exp_date_entry.get(), "%Y-%m-%d").date() if self.exp_date_entry.get() else None
        except ValueError:
            show_error("Invalid Date", "Dates must be in YYYY-MM-DD format."); return
        if not self.plate_entry.get():
            show_error("Missing", "Plate No is required."); return
        reg = Registration(registration_no=0,
                           plate_no=self.plate_entry.get(),
                           registration_date=reg_date, expiry_date=exp_date,
                           status=self.status_entry.get() or None)
        if self.registration_ctrl.insert_registration(reg) is None:
            show_error("Failed to add registration."); return
        show_success("Registration added.")
        self.refresh(); self.clear_form()

    def on_edit(self):
        if self.selected_id is None:
            show_warning("Select a registration to edit."); return
        try:
            reg_date = datetime.strptime(self.reg_date_entry.get(), "%Y-%m-%d").date() if self.reg_date_entry.get() else None
            exp_date = datetime.strptime(self.exp_date_entry.get(), "%Y-%m-%d").date() if self.exp_date_entry.get() else None
        except ValueError:
            show_error("Invalid Date", "Dates must be in YYYY-MM-DD format."); return
        reg = Registration(registration_no=self.selected_id,
                           plate_no=self.plate_entry.get() or None,
                           registration_date=reg_date, expiry_date=exp_date,
                           status=self.status_entry.get() or None)
        if self.registration_ctrl.update_registration(reg) is None:
            show_error("Failed to update registration."); return
        show_success("Registration updated.")
        self.refresh(); self.clear_form()

    def on_delete(self):
        if self.selected_id is None:
            show_warning("Select a registration to delete."); return
        if not show_confirm("Delete this registration?"): return
        if self.registration_ctrl.delete_registration(self.selected_id) is None:
            show_error("Failed to delete registration."); return
        show_success("Registration deleted.")
        self.refresh(); self.clear_form()

    def on_filter_plate(self):
        plate = self.filter_plate.get().strip()
        if not plate: self.refresh(); return
        self._render_rows(self.registration_ctrl.get_by_vehicle(plate))

    def clear_form(self):
        for e in [self.plate_entry, self.reg_date_entry, self.exp_date_entry]:
            e.delete(0, "end")
        self.status_entry.set("")
        self.selected_id = None

    def on_row_select(self, event): pass