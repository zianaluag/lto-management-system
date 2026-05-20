import customtkinter as ctk
from datetime import datetime
from views.dialog import show_error, show_success, show_warning, show_confirm

from controllers.driver_controller import DriverController
from models.driver import Driver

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
    "valid":     ("#D1FAE5", "#065F46"),
    "expired":   ("#FEE2E2", "#991B1B"),
    "suspended": ("#FEF3C7", "#92400E"),
    "revoked":   ("#F3F4F6", "#374151"),
}

# Fixed pixel widths — used by BOTH header and rows so they always align
COL_SPECS = [
    ("ID",         50),
    ("Full Name",  220),
    ("Birthdate",  110),
    ("Sex",        50),
    ("License No", 140),
    ("Type",       160),
    ("Status",     110),
]


def _card(parent, **kw):
    return ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=12,
                        border_width=1, border_color=BORDER, **kw)


def _racing_divider(parent):
    div = ctk.CTkFrame(parent, fg_color="transparent")
    div.pack(fill="x", padx=16, pady=(4, 10))
    ctk.CTkFrame(div, height=3, fg_color=GOLD,     corner_radius=2).pack(fill="x")
    ctk.CTkFrame(div, height=2, fg_color=RED_RACE, corner_radius=2).pack(fill="x", pady=(2, 0))


def _section_label(parent, text: str):
    ctk.CTkLabel(parent, text=text,
                 font=ctk.CTkFont(size=11, weight="bold"),
                 text_color=TEXT_MUTED).pack(anchor="w", padx=16, pady=(14, 0))
    _racing_divider(parent)


# ── Driver Modal ──────────────────────────────────────────────────────────────
class DriverModal(ctk.CTkToplevel):

    def __init__(self, parent, driver_ctrl: DriverController,
                 driver: Driver | None = None, on_save=None):
        super().__init__(parent)
        self.driver_ctrl = driver_ctrl
        self.driver      = driver
        self.on_save     = on_save
        self.is_edit     = driver is not None

        self.title("Edit Driver" if self.is_edit else "Add New Driver")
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

    def _field(self, parent, label: str, widget):
        """Single label + widget stacked vertically in a frame."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        ctk.CTkLabel(frame, text=label,
                     font=ctk.CTkFont(size=11),
                     text_color=TEXT_MUTED, anchor="w").pack(anchor="w", pady=(0, 3))
        widget_instance = widget(frame)
        widget_instance.pack(fill="x")
        return frame, widget_instance

    def _build(self):
        # ── Header ────────────────────────────────────────────────────────────
        header = ctk.CTkFrame(self, fg_color=NAVY, corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)

        icon  = "✎  " if self.is_edit else "＋  "
        title = "Edit Driver" if self.is_edit else "Add New Driver"
        ctk.CTkLabel(header, text=f"{icon}{title}",
                     font=ctk.CTkFont(size=15, weight="bold"),
                     text_color=GOLD).pack(side="left", padx=20, pady=16)

        # Racing stripe
        stripe = ctk.CTkFrame(self, fg_color="transparent", height=5)
        stripe.pack(fill="x")
        ctk.CTkFrame(stripe, height=3, fg_color=GOLD).place(relx=0, rely=0, relwidth=1)
        ctk.CTkFrame(stripe, height=2, fg_color=RED_RACE).place(relx=0, rely=0.6, relwidth=1)

        # ── Form — 2-col grid ─────────────────────────────────────────────────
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
            f.grid(row=row, column=col, padx=(0 if col == 0 else 8, 8 if col == 0 else 0),
                   pady=6, sticky="ew")
            ctk.CTkLabel(f, text=label, font=ctk.CTkFont(size=11),
                         text_color=TEXT_MUTED, anchor="w").pack(anchor="w", pady=(0, 3))
            w = make_widget(f)
            w.pack(fill="x")
            return w

        self.name_entry           = field("Full Name",              entry("e.g. Juan dela Cruz"),                        0, 0)
        self.birthdate_entry      = field("Birthdate (YYYY-MM-DD)", entry("YYYY-MM-DD"),                                 0, 1)
        self.sex_combo            = field("Sex",                    combo(["M", "F"]),                                   1, 0)
        self.address_entry        = field("Address",                entry("City, Province"),                             1, 1)
        self.license_no_entry     = field("License No",             entry("e.g. D01-90-001234"),                         2, 0)
        self.license_type_combo   = field("License Type",           combo(["Student","Non-Professional","Professional"]), 2, 1)
        self.license_status_combo = field("License Status",         combo(["valid","expired","suspended","revoked"]),     3, 0)
        self.issued_entry         = field("Issued (YYYY-MM-DD)",    entry("YYYY-MM-DD"),                                 3, 1)
        self.expiry_entry         = field("Expiry (YYYY-MM-DD)",    entry("YYYY-MM-DD"),                                 4, 0)

        # ── Footer buttons ────────────────────────────────────────────────────
        ctk.CTkFrame(self, height=1, fg_color=BORDER).pack(fill="x", padx=20)

        btn_row = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        btn_row.pack(fill="x", padx=20, pady=14)

        ctk.CTkButton(btn_row, text="Cancel", width=110, height=36,
                      fg_color="transparent", hover_color=BORDER,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, command=self.destroy
                      ).pack(side="right", padx=(8, 0))

        save_text = "💾  Save Changes" if self.is_edit else "＋  Add Driver"
        ctk.CTkButton(btn_row, text=save_text, width=150, height=36,
                      fg_color=NAVY, hover_color=NAVY_HOVER,
                      text_color=GOLD, corner_radius=8,
                      font=ctk.CTkFont(size=13, weight="bold"),
                      command=self._on_save
                      ).pack(side="right")

    def _prefill(self):
        d = self.driver
        if d.full_name:       self.name_entry.insert(0, d.full_name)
        if d.birthdate:       self.birthdate_entry.insert(0, str(d.birthdate))
        if d.sex:             self.sex_combo.set(d.sex)
        if d.address:         self.address_entry.insert(0, d.address)
        if d.license_no:      self.license_no_entry.insert(0, d.license_no)
        if d.license_type:    self.license_type_combo.set(d.license_type)
        if d.license_status:  self.license_status_combo.set(d.license_status)
        if d.license_issued:  self.issued_entry.insert(0, str(d.license_issued))
        if d.license_expiry:  self.expiry_entry.insert(0, str(d.license_expiry))

    def _on_save(self):
        try:
            birthdate = datetime.strptime(self.birthdate_entry.get(), "%Y-%m-%d").date() \
                        if self.birthdate_entry.get() else None
            issued    = datetime.strptime(self.issued_entry.get(), "%Y-%m-%d").date() \
                        if self.issued_entry.get() else None
            expiry    = datetime.strptime(self.expiry_entry.get(), "%Y-%m-%d").date() \
                        if self.expiry_entry.get() else None
        except ValueError:
            show_error("Invalid Date", "Dates must be in YYYY-MM-DD format.")
            return

        driver = Driver(
            driver_id=self.driver.driver_id if self.is_edit else 0,
            full_name=self.name_entry.get() or None,
            birthdate=birthdate,
            sex=self.sex_combo.get() or None,
            address=self.address_entry.get() or None,
            license_no=self.license_no_entry.get() or None,
            license_type=self.license_type_combo.get() or None,
            license_status=self.license_status_combo.get() or None,
            license_issued=issued,
            license_expiry=expiry,
        )

        if self.is_edit:
            result = self.driver_ctrl.update_driver(driver)
            msg    = "Driver updated! 🏁"
        else:
            result = self.driver_ctrl.insert_driver(driver)
            msg    = "Driver added to the roster! 🚗"

        if result is None:
            show_error("Error", "Failed to save driver. Check your inputs.")
            return

        show_success("Success", msg)
        if self.on_save:
            self.on_save()
        self.destroy()


# ── Driver Tab ────────────────────────────────────────────────────────────────
class DriverTab:
    def __init__(self, parent: ctk.CTkFrame, driver_ctrl: DriverController):
        self.parent       = parent
        self.driver_ctrl  = driver_ctrl
        self.selected_id: int | None = None
        self._row_data:   list       = []
        self._row_frames: list       = []
        self.build()

    def build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Search + filter card ──────────────────────────────────────────────
        top_card = _card(self.parent)
        top_card.grid(row=0, column=0, padx=20, pady=(20, 8), sticky="ew")

        search_row = ctk.CTkFrame(top_card, fg_color="transparent")
        search_row.pack(fill="x", padx=16, pady=(14, 6))
        search_row.columnconfigure(1, weight=1)

        ctk.CTkLabel(search_row, text="Search by Name",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).grid(row=0, column=0, padx=(0, 12), sticky="w")

        self.search_entry = ctk.CTkEntry(
            search_row, height=34, placeholder_text="Type a name…",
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

        ctk.CTkLabel(filter_row, text="License Type:",
                     font=ctk.CTkFont(size=12), text_color=TEXT_MUTED
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.filter_type = ctk.CTkComboBox(
            filter_row, values=["All", "Student", "Non-Professional", "Professional"],
            width=180, height=30, state="readonly",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT,
            button_color=GOLD, button_hover_color=GOLD_HOVER,
            dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
            corner_radius=6, command=self._on_filter_change)
        self.filter_type.set("All")
        self.filter_type.pack(side="left", padx=(0, 20), pady=8)

        ctk.CTkLabel(filter_row, text="Status:",
                     font=ctk.CTkFont(size=12), text_color=TEXT_MUTED
                     ).pack(side="left", padx=(0, 6))
        self.filter_status = ctk.CTkComboBox(
            filter_row, values=["All", "valid", "expired", "suspended", "revoked"],
            width=160, height=30, state="readonly",
            fg_color=SURFACE, border_color=BORDER, text_color=TEXT,
            button_color=GOLD, button_hover_color=GOLD_HOVER,
            dropdown_fg_color=SURFACE, dropdown_text_color=TEXT,
            corner_radius=6, command=self._on_filter_change)
        self.filter_status.set("All")
        self.filter_status.pack(side="left", pady=8)

        # ── Table card ────────────────────────────────────────────────────────
        table_card = _card(self.parent)
        table_card.grid(row=1, column=0, padx=20, pady=8, sticky="ew")

        _section_label(table_card, "DRIVER RECORDS")

        # Header — same fixed widths as COL_SPECS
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
            left_btns, text="＋  Add Driver", width=130, height=38,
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
        if self.selected_id is None:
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
            name = next((d.full_name for d in self._row_data
                         if d.driver_id == self.selected_id), "Driver")
            self.selection_label.configure(
                text=f"🏎️  Selected: {name}", text_color=NAVY)

    # ── Row renderer ──────────────────────────────────────────────────────────
    def _render_rows(self, drivers):
        for w in self.rows_frame.winfo_children():
            w.destroy()
        self._row_data   = drivers
        self._row_frames = []
        self.selected_id = None
        self._update_buttons()

        if not drivers:
            ctk.CTkLabel(self.rows_frame,
                         text="🏁  No drivers on the track yet.\n    Add one to get started.",
                         font=ctk.CTkFont(size=13), text_color=TEXT_MUTED,
                         justify="center").pack(pady=40)
            return

        for i, d in enumerate(drivers):
            row_bg = SURFACE if i % 2 == 0 else "#F8FAFC"
            rf = ctk.CTkFrame(self.rows_frame, fg_color=row_bg,
                               corner_radius=6, cursor="hand2")
            rf.pack(fill="x", pady=1)

            values = [d.driver_id, d.full_name, d.birthdate,
                      d.sex, d.license_no, d.license_type, d.license_status]

            for j, (val, (_, col_w)) in enumerate(zip(values, COL_SPECS)):
                if j == 6:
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

            # Gold left-border accent
            accent = ctk.CTkFrame(rf, width=4, fg_color="transparent", corner_radius=2)
            accent.place(x=0, rely=0, relheight=1)

            self._row_frames.append((rf, accent, i, row_bg))

            def _on_hover(event, row_frame=rf, bg=row_bg, row_idx=i, is_enter=True):
                if self.selected_id != self._row_data[row_idx].driver_id:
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
        self.selected_id = self._row_data[idx].driver_id
        self._update_buttons()

    # ── CRUD ──────────────────────────────────────────────────────────────────
    def on_add(self):
        DriverModal(self.parent, self.driver_ctrl, on_save=self.refresh)

    def on_edit(self):
        if self.selected_id is None:
            return
        driver = self.driver_ctrl.get_driver_by_id(self.selected_id)
        if driver is None:
            show_error("Error", "Could not load driver data.")
            return
        DriverModal(self.parent, self.driver_ctrl, driver=driver, on_save=self.refresh)

    def on_delete(self):
        if self.selected_id is None:
            return
        driver = self.driver_ctrl.get_driver_by_id(self.selected_id)
        name   = driver.full_name if driver else f"Driver #{self.selected_id}"
        if not show_confirm("Confirm Delete",
                            f"Send {name} to the pit stop?\n\nThis cannot be undone."):
            return
        result = self.driver_ctrl.delete_driver(self.selected_id)
        if result is False:
            show_error("Cannot Delete",
                       "This driver still owns vehicles or has violations on record. "
                       "Remove those first.")
            return
        if result is None:
            show_error("Error", "Failed to delete driver.")
            return
        show_success("Removed 🏁", f"{name} has been removed from the roster.")
        self.refresh()

    def clear_selection(self):
        self.selected_id = None
        self._update_buttons()
        for rf, accent, i, row_bg in self._row_frames:
            rf.configure(fg_color=SURFACE if i % 2 == 0 else "#F8FAFC")
            accent.configure(fg_color="transparent")

    def refresh(self):
        self._render_rows(self.driver_ctrl.get_all_drivers())

    def on_search(self):
        kw = self.search_entry.get().strip()
        if not kw:
            self.refresh()
            return
        self._render_rows(self.driver_ctrl.search_by_name(kw))

    def on_filter(self):
        lt = self.filter_type.get()
        ls = self.filter_status.get()

        if lt != "All" and ls != "All":
            self._render_rows(self.driver_ctrl.filter_by_type_and_status(lt, ls))
        elif lt != "All":
            self._render_rows(self.driver_ctrl.filter_by_license_type(lt))
        elif ls != "All":
            self._render_rows(self.driver_ctrl.filter_by_license_status(ls))
        else:
            self.refresh()

    def _on_filter_change(self, _=None):
        self.on_filter()

    def on_row_select(self, event): pass
    def clear_form(self): self.clear_selection()