import customtkinter as ctk
from datetime import datetime
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.violation_controller import ViolationController
from models.violation import Violation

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

STATUS_COLORS = {
    "unpaid":    ("#FEE2E2", "#991B1B"),
    "paid":      ("#D1FAE5", "#065F46"),
    "contested": ("#FEF3C7", "#92400E"),
}

COL_SPECS = [
    ("ID",      45), ("Driver",  60), ("Plate",   80),
    ("Type",   130), ("Date",    90), ("Location",110),
    ("City",    80), ("Fine",    75), ("Status",  100),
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


# ── Violation Modal (Add / Edit) ──────────────────────────────────────────────
class ViolationModal(ctk.CTkToplevel):

    def __init__(self, parent, violation_ctrl: ViolationController,
                 violation: Violation | None = None, on_save=None):
        super().__init__(parent)
        self.violation_ctrl = violation_ctrl
        self.violation      = violation
        self.on_save        = on_save
        self.is_edit        = violation is not None

        self.title("Edit Violation" if self.is_edit else "Add New Violation")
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
        header = ctk.CTkFrame(self, fg_color=NAVY, corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        icon  = "✎  " if self.is_edit else "＋  "
        title = "Edit Violation" if self.is_edit else "Add New Violation"
        ctk.CTkLabel(header, text=f"{icon}{title}",
                     font=ctk.CTkFont(size=15, weight="bold"),
                     text_color=GOLD).pack(side="left", padx=20, pady=16)

        stripe = ctk.CTkFrame(self, fg_color="transparent", height=5)
        stripe.pack(fill="x")
        ctk.CTkFrame(stripe, height=3, fg_color=GOLD).place(relx=0, rely=0, relwidth=1)
        ctk.CTkFrame(stripe, height=2, fg_color=RED_RACE).place(relx=0, rely=0.6, relwidth=1)

        form = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=0)
        form.pack(fill="both", expand=True, padx=20, pady=16)
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        def entry(placeholder=""):
            def make(p):
                return ctk.CTkEntry(p, height=36, placeholder_text=placeholder,
                                    fg_color=BG, border_color=BORDER,
                                    text_color=TEXT, corner_radius=8)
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

        self.driver_id_entry = field("Driver ID",            entry("e.g. 42"),          0, 0)
        self.plate_entry     = field("Plate No",             entry("e.g. ABC 1234"),     0, 1)
        self.type_entry      = field("Violation Type",       entry("e.g. Overspeeding"), 1, 0)
        self.date_entry      = field("Date (YYYY-MM-DD)",    entry("YYYY-MM-DD"),         1, 1)
        self.location_entry  = field("Location",             entry("Street / Highway"),   2, 0)
        self.city_entry      = field("City",                 entry("e.g. Lipa City"),     2, 1)
        self.fine_entry      = field("Fine Amount",          entry("e.g. 1500.00"),       3, 0)
        self.officer_entry   = field("Officer",              entry("Officer name"),        3, 1)
        self.status_combo    = field("Status",               combo(["unpaid", "paid", "contested"]), 4, 0)

        ctk.CTkFrame(self, height=1, fg_color=BORDER).pack(fill="x", padx=20)
        btn_row = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        btn_row.pack(fill="x", padx=20, pady=14)

        ctk.CTkButton(btn_row, text="Cancel", width=110, height=36,
                      fg_color="transparent", hover_color=BORDER,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.destroy
                      ).pack(side="right", padx=(8, 0))

        save_text = "💾  Save Changes" if self.is_edit else "＋  Add Violation"
        ctk.CTkButton(btn_row, text=save_text, width=150, height=36,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color=GOLD, corner_radius=8,
                      font=ctk.CTkFont(size=13, weight="bold"),
                      command=self._on_save).pack(side="right")

    def _prefill(self):
        v = self.violation
        if v.driver_id:      self.driver_id_entry.insert(0, str(v.driver_id))
        if v.plate_no:       self.plate_entry.insert(0, v.plate_no)
        if v.violation_type: self.type_entry.insert(0, v.violation_type)
        if v.violation_date: self.date_entry.insert(0, str(v.violation_date))
        if v.location:       self.location_entry.insert(0, v.location)
        if v.city:           self.city_entry.insert(0, v.city)
        if v.fine_amount:    self.fine_entry.insert(0, str(v.fine_amount))
        if v.officer:        self.officer_entry.insert(0, v.officer)
        if v.status:         self.status_combo.set(v.status)

    def _on_save(self):
        try:
            driver_id = int(self.driver_id_entry.get()) if self.driver_id_entry.get() else None
            fine      = float(self.fine_entry.get())    if self.fine_entry.get()      else None
        except ValueError:
            show_error("Invalid Number", "Driver ID must be an integer, fine must be a number.")
            return
        try:
            viol_date = datetime.strptime(self.date_entry.get(), "%Y-%m-%d").date() \
                        if self.date_entry.get() else None
        except ValueError:
            show_error("Invalid Date", "Date must be in YYYY-MM-DD format.")
            return

        viol = Violation(
            violation_id=self.violation.violation_id if self.is_edit else 0,
            driver_id=driver_id,
            plate_no=self.plate_entry.get() or None,
            violation_type=self.type_entry.get() or None,
            violation_date=viol_date,
            location=self.location_entry.get() or None,
            city=self.city_entry.get() or None,
            fine_amount=fine,
            officer=self.officer_entry.get() or None,
            status=self.status_combo.get() or "unpaid",
        )

        if self.is_edit:
            result = self.violation_ctrl.update_violation(viol) \
                     if hasattr(self.violation_ctrl, 'update_violation') \
                     else self.violation_ctrl.update_status(viol.violation_id, viol.status)
            msg = "Violation updated! 🚨"
        else:
            result = self.violation_ctrl.insert_violation(viol)
            msg    = "Violation recorded! 🚨"

        if result is None:
            show_error("Error", "Failed to save violation.")
            return

        show_success("Success", msg)
        if self.on_save:
            self.on_save()
        self.destroy()


# ── Status-only Modal ─────────────────────────────────────────────────────────
class StatusModal(ctk.CTkToplevel):
    """Slim modal just for updating violation status."""

    def __init__(self, parent, violation_ctrl: ViolationController,
                 violation: Violation, on_save=None):
        super().__init__(parent)
        self.violation_ctrl = violation_ctrl
        self.violation      = violation
        self.on_save        = on_save

        self.title("Update Status")
        self.resizable(False, False)
        self.configure(fg_color=BG)
        self._build()
        self.after(100, self._center)
        self.after(150, self._safe_grab)

    def _center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")

    def _safe_grab(self):
        try:
            self.grab_set()
        except Exception:
            pass

    def _build(self):
        header = ctk.CTkFrame(self, fg_color=NAVY, corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text=f"⚠️  Update Status — Violation #{self.violation.violation_id}",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=GOLD).pack(side="left", padx=20, pady=16)

        stripe = ctk.CTkFrame(self, fg_color="transparent", height=5)
        stripe.pack(fill="x")
        ctk.CTkFrame(stripe, height=3, fg_color=GOLD).place(relx=0, rely=0, relwidth=1)
        ctk.CTkFrame(stripe, height=2, fg_color=RED_RACE).place(relx=0, rely=0.6, relwidth=1)

        body = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=0)
        body.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(body, text="New Status",
                     font=ctk.CTkFont(size=11), text_color=TEXT_MUTED,
                     anchor="w").pack(anchor="w", pady=(0, 6))
        self.status_combo = ctk.CTkComboBox(
            body, values=["unpaid", "paid", "contested"], height=36,
            fg_color=BG, border_color=BORDER, text_color=TEXT,
            button_color=GOLD, button_hover_color=GOLD_HOVER,
            dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
            dropdown_hover_color=BG, corner_radius=8, state="readonly")
        self.status_combo.pack(fill="x")
        if self.violation.status:
            self.status_combo.set(self.violation.status)

        ctk.CTkFrame(self, height=1, fg_color=BORDER).pack(fill="x", padx=20)
        btn_row = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        btn_row.pack(fill="x", padx=20, pady=14)

        ctk.CTkButton(btn_row, text="Cancel", width=110, height=36,
                      fg_color="transparent", hover_color=BORDER,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.destroy
                      ).pack(side="right", padx=(8, 0))
        ctk.CTkButton(btn_row, text="💾  Update Status", width=150, height=36,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color=GOLD, corner_radius=8,
                      font=ctk.CTkFont(size=13, weight="bold"),
                      command=self._on_save).pack(side="right")

    def _on_save(self):
        status = self.status_combo.get()
        if not status:
            show_error("Missing", "Please select a status.")
            return
        result = self.violation_ctrl.update_status(self.violation.violation_id, status)
        if result is None:
            show_error("Error", "Failed to update status.")
            return
        show_success("Success", "Status updated! ✅")
        if self.on_save:
            self.on_save()
        self.destroy()


# ── Violation Tab ─────────────────────────────────────────────────────────────
class ViolationTab:
    def __init__(self, parent: ctk.CTkFrame, violation_ctrl: ViolationController):
        self.parent         = parent
        self.violation_ctrl = violation_ctrl
        self.selected_id: int | None = None
        self._row_data:   list       = []
        self._row_frames: list       = []
        self.build()

    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Filter card ───────────────────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")

        filter_row = ctk.CTkFrame(top_card, fg_color="transparent")
        filter_row.pack(fill="x", padx=16, pady=(14, 6))
        filter_row.columnconfigure(1, weight=1)

        ctk.CTkLabel(filter_row, text="Filter by Driver",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).grid(row=0, column=0, padx=(0, 12), sticky="w")

        self.filter_driver = ctk.CTkEntry(
            filter_row, height=34, placeholder_text="Driver ID…",
            fg_color=BG, border_color=BORDER, text_color=TEXT, corner_radius=8)
        self.filter_driver.grid(row=0, column=1, sticky="ew", padx=(0, 8))
        self.filter_driver.bind("<Return>", lambda e: self.on_filter_driver())

        ctk.CTkButton(filter_row, text="Filter", width=90, height=34,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color="white", corner_radius=8,
                      command=self.on_filter_driver).grid(row=0, column=2, padx=(0, 6))
        ctk.CTkButton(filter_row, text="Show All", width=90, height=34,
                      fg_color="transparent", hover_color=BG,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.refresh).grid(row=0, column=3)

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")
        _section_label(table_card, "VIOLATION RECORDS")

        header = ctk.CTkFrame(table_card, fg_color=BG, corner_radius=6)
        header.pack(fill="x", padx=16, pady=(0, 4))
        for i, (col_name, col_w) in enumerate(COL_SPECS):
            ctk.CTkLabel(header, text=col_name, width=col_w,
                         font=ctk.CTkFont(size=11, weight="bold"),
                         text_color=TEXT_MUTED, anchor="w"
                         ).grid(row=0, column=i, padx=4, pady=8, sticky="w")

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
            left_btns, text="＋  Add Violation", width=140, height=38,
            fg_color=NAVY, hover_color=NAVY_HOVER,
            text_color=GOLD, corner_radius=8,
            font=ctk.CTkFont(size=13, weight="bold"),
            command=self.on_add)
        self.btn_add.pack(side="left", padx=(0, 8))

        self.btn_status = ctk.CTkButton(
            left_btns, text="⚠️  Update Status", width=140, height=38,
            fg_color="#9CA3AF", text_color="white", corner_radius=8,
            font=ctk.CTkFont(size=13),
            command=self.on_update_status, state="disabled")
        self.btn_status.pack(side="left", padx=(0, 8))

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
        if self.selected_id is None:
            for btn in [self.btn_status, self.btn_edit, self.btn_delete]:
                btn.configure(state="disabled", fg_color="#9CA3AF")
            self.btn_clear.configure(state="disabled", text_color="#9CA3AF")
            self.selection_label.configure(
                text="Click a row to select  ·  then Edit or Delete",
                text_color=TEXT_MUTED)
        else:
            self.btn_status.configure(state="normal", fg_color="#D97706", hover_color="#B45309")
            self.btn_edit.configure(state="normal",   fg_color=BTN_BLUE)
            self.btn_delete.configure(state="normal", fg_color=DANGER)
            self.btn_clear.configure(state="normal",  text_color=TEXT_MUTED)
            v = next((x for x in self._row_data if x.violation_id == self.selected_id), None)
            label = f"Violation #{self.selected_id}" + (f" — {v.violation_type}" if v and v.violation_type else "")
            self.selection_label.configure(text=f"🚨  Selected: {label}", text_color=NAVY)

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, violations):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data   = violations
        self._row_frames = []
        self.selected_id = None
        self._update_buttons()

        if not violations:
            ctk.CTkLabel(self.rows_frame,
                         text="🚦  No violations on record.\n    Add one to get started.",
                         font=ctk.CTkFont(size=13), text_color=TEXT_MUTED,
                         justify="center").pack(pady=40)
            return

        for i, v in enumerate(violations):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)

            values = [v.violation_id, v.driver_id, v.plate_no, v.violation_type,
                      v.violation_date, v.location, v.city, v.fine_amount, v.status]

            for j, (val, (_, col_w)) in enumerate(zip(values, COL_SPECS)):
                if j == 8:  # status badge
                    cell = ctk.CTkFrame(rf, fg_color="transparent", width=col_w)
                    cell.grid(row=0, column=j, padx=4, pady=6, sticky="w")
                    bg_c, fg_c = STATUS_COLORS.get(str(val), ("#F3F4F6", "#374151"))
                    ctk.CTkLabel(cell, text=str(val) if val else "—",
                                 fg_color=bg_c, text_color=fg_c,
                                 corner_radius=4, padx=8,
                                 font=ctk.CTkFont(size=11, weight="bold"),
                                 height=24).pack(anchor="w")
                else:
                    ctk.CTkLabel(rf, text=str(val) if val is not None else "—",
                                 width=col_w, font=ctk.CTkFont(size=12),
                                 text_color=TEXT, anchor="w"
                                 ).grid(row=0, column=j, padx=4, pady=8, sticky="w")

            accent = ctk.CTkFrame(rf, width=4, fg_color="transparent", corner_radius=2)
            accent.place(x=0, rely=0, relheight=1)
            self._row_frames.append((rf, accent, i, row_bg))

            def _on_hover(event, row_frame=rf, bg=row_bg, row_idx=i, is_enter=True):
                if self.selected_id != self._row_data[row_idx].violation_id:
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
        self.selected_id = self._row_data[idx].violation_id
        self._update_buttons()

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def on_add(self):
        ViolationModal(self.parent, self.violation_ctrl, on_save=self.refresh)

    def on_edit(self):
        if self.selected_id is None:
            return
        v = next((x for x in self._row_data if x.violation_id == self.selected_id), None)
        if v is None:
            show_error("Error", "Could not load violation data.")
            return
        ViolationModal(self.parent, self.violation_ctrl, violation=v, on_save=self.refresh)

    def on_update_status(self):
        if self.selected_id is None:
            return
        v = next((x for x in self._row_data if x.violation_id == self.selected_id), None)
        if v is None:
            show_error("Error", "Could not load violation data.")
            return
        StatusModal(self.parent, self.violation_ctrl, violation=v, on_save=self.refresh)

    def on_delete(self):
        if self.selected_id is None:
            return
        if not show_confirm("Confirm Delete",
                            f"Delete Violation #{self.selected_id}?\n\nThis cannot be undone."):
            return
        if self.violation_ctrl.delete_violation(self.selected_id) is None:
            show_error("Error", "Failed to delete violation.")
            return
        show_success("Removed 🚨", f"Violation #{self.selected_id} removed.")
        self.refresh()

    def clear_selection(self):
        self.selected_id = None
        self._update_buttons()
        for rf, accent, i, row_bg in self._row_frames:
            rf.configure(fg_color=SURFACE if i % 2 == 0 else "#F8FAFC")
            accent.configure(fg_color="transparent")

    def refresh(self):
        self._render_rows(self.violation_ctrl.get_all_violations())

    def on_filter_driver(self):
        s = self.filter_driver.get().strip()
        if not s:
            self.refresh()
            return
        try:
            driver_id = int(s)
        except ValueError:
            show_error("Invalid", "Driver ID must be a number.")
            return
        self._render_rows(self.violation_ctrl.get_by_driver(driver_id))

    def on_row_select(self, event): pass
    def clear_form(self): self.clear_selection()