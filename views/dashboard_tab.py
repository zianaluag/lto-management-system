import tkinter as tk
import customtkinter as ctk
from datetime import date

from controllers.driver_controller import DriverController
from controllers.vehicle_controller import VehicleController
from controllers.registration_controller import RegistrationController
from controllers.violation_controller import ViolationController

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
SUCCESS     = "#10B981"
WARNING     = "#F59E0B"
INFO        = "#3B82F6"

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


# ── Stat card widget ──────────────────────────────────────────────────────────
def _stat_card(parent, icon: str, label: str, value: str,
               accent: str = NAVY, sub: str = ""):
    card = ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=12,
                        border_width=1, border_color=BORDER)

    # Left accent bar
    ctk.CTkFrame(card, width=5, fg_color=accent, corner_radius=3
                 ).place(x=0, rely=0, relheight=1)

    inner = ctk.CTkFrame(card, fg_color="transparent")
    inner.pack(fill="both", expand=True, padx=(18, 14), pady=14)

    top = ctk.CTkFrame(inner, fg_color="transparent")
    top.pack(fill="x")

    ctk.CTkLabel(top, text=icon, font=ctk.CTkFont(size=22),
                 text_color=accent).pack(side="left")

    right = ctk.CTkFrame(top, fg_color="transparent")
    right.pack(side="right", anchor="e")

    ctk.CTkLabel(right, text=value,
                 font=ctk.CTkFont(size=26, weight="bold"),
                 text_color=TEXT).pack(anchor="e")

    ctk.CTkLabel(inner, text=label,
                 font=ctk.CTkFont(size=12),
                 text_color=TEXT_MUTED, anchor="w").pack(fill="x", pady=(6, 0))

    if sub:
        ctk.CTkLabel(inner, text=sub,
                     font=ctk.CTkFont(size=10),
                     text_color=accent, anchor="w").pack(fill="x")

    return card


# ── Horizontal bar chart (pure tkinter Canvas) ────────────────────────────────
class _BarChart(ctk.CTkFrame):
    """Simple horizontal bar chart rendered on a Canvas."""

    def __init__(self, parent, data: list[tuple[str, int]], color=NAVY, **kw):
        super().__init__(parent, fg_color="transparent", **kw)
        self._data  = data
        self._color = color
        self._canvas = tk.Canvas(self, bg=SURFACE, bd=0, highlightthickness=0)
        self._canvas.pack(fill="both", expand=True)
        self.bind("<Configure>", lambda e: self._render())

    def _render(self):
        c = self._canvas
        c.delete("all")
        W = c.winfo_width()
        H = c.winfo_height()
        if not self._data or W < 10 or H < 10:
            return

        n       = len(self._data)
        pad_l   = 140   # label column width
        pad_r   = 50
        pad_t   = 12
        row_h   = max(20, (H - pad_t * 2) // n)
        bar_h   = max(10, int(row_h * 0.55))
        max_val = max(v for _, v in self._data) or 1

        for i, (label, val) in enumerate(self._data):
            y_center = pad_t + i * row_h + row_h // 2
            y0 = y_center - bar_h // 2
            y1 = y_center + bar_h // 2

            # Label
            c.create_text(pad_l - 8, y_center, text=label,
                          anchor="e", fill=TEXT_MUTED,
                          font=("Helvetica", 9))

            # Track
            c.create_rectangle(pad_l, y0, W - pad_r, y1,
                                fill="#F1F5F9", outline="", width=0)

            # Bar
            bar_w = int((val / max_val) * (W - pad_l - pad_r))
            if bar_w > 0:
                # Rounded effect via two rects + oval cap
                c.create_rectangle(pad_l, y0, pad_l + bar_w, y1,
                                   fill=self._color, outline="", width=0)

            # Value label
            c.create_text(pad_l + bar_w + 6, y_center,
                          text=str(val), anchor="w",
                          fill=TEXT, font=("Helvetica", 9, "bold"))


# ── Mini donut chart (Canvas) ─────────────────────────────────────────────────
class _DonutChart(ctk.CTkFrame):
    """Donut / pie chart with a centre label."""

    PALETTE = [GOLD, NAVY, RED_RACE, SUCCESS, INFO, WARNING, "#8B5CF6", "#EC4899"]

    def __init__(self, parent, data: list[tuple[str, int]],
                 center_label="", **kw):
        super().__init__(parent, fg_color="transparent", **kw)
        self._data         = data
        self._center_label = center_label
        self._canvas = tk.Canvas(self, bg=SURFACE, bd=0, highlightthickness=0)
        self._canvas.pack(fill="both", expand=True)
        self.bind("<Configure>", lambda e: self._render())

    def _render(self):
        c = self._canvas
        c.delete("all")
        W = c.winfo_width()
        H = c.winfo_height()
        if not self._data or W < 10 or H < 10:
            return

        total = sum(v for _, v in self._data) or 1
        margin   = 16
        legend_h = max(1, len(self._data)) * 18 + 8
        chart_h  = H - legend_h - margin
        size     = min(W - margin * 2, chart_h) - 4
        if size < 20:
            return

        cx = W // 2
        cy = margin + size // 2
        r_out = size // 2
        r_in  = int(r_out * 0.55)

        x0, y0 = cx - r_out, cy - r_out
        x1, y1 = cx + r_out, cy + r_out

        start = 0.0
        for i, (label, val) in enumerate(self._data):
            extent = 360 * val / total
            color  = self.PALETTE[i % len(self.PALETTE)]
            c.create_arc(x0, y0, x1, y1,
                         start=start, extent=extent,
                         fill=color, outline=SURFACE, width=2, style=tk.ARC if False else tk.PIESLICE)
            start += extent

        # Donut hole
        c.create_oval(cx - r_in, cy - r_in, cx + r_in, cy + r_in,
                      fill=SURFACE, outline=SURFACE)

        # Centre text
        c.create_text(cx, cy - 8, text=str(total),
                      font=("Helvetica", 14, "bold"), fill=TEXT)
        c.create_text(cx, cy + 10, text=self._center_label,
                      font=("Helvetica", 8), fill=TEXT_MUTED)

        # Legend
        ly = H - legend_h + 4
        cols = 2
        col_w = W // cols
        for i, (label, val) in enumerate(self._data):
            color = self.PALETTE[i % len(self.PALETTE)]
            lx = (i % cols) * col_w + 12
            row = i // cols
            c.create_rectangle(lx, ly + row * 18, lx + 10, ly + row * 18 + 10,
                                fill=color, outline="")
            pct = f"{val/total*100:.0f}%"
            c.create_text(lx + 14, ly + row * 18 + 5,
                          text=f"{label} {pct}",
                          anchor="w", fill=TEXT_MUTED,
                          font=("Helvetica", 8))


# ── Recent activity row ───────────────────────────────────────────────────────
def _activity_row(parent, icon: str, title: str, sub: str,
                  badge: str = "", badge_colors=("#F3F4F6", "#374151"), alt=False):
    row = ctk.CTkFrame(parent,
                       fg_color=SURFACE if not alt else "#F8FAFC",
                       corner_radius=6)
    row.pack(fill="x", pady=1)

    ctk.CTkLabel(row, text=icon, font=ctk.CTkFont(size=14),
                 text_color=TEXT_MUTED, width=32).grid(row=0, column=0, padx=(10, 4), pady=8)

    ctk.CTkLabel(row, text=title, font=ctk.CTkFont(size=12, weight="bold"),
                 text_color=TEXT, anchor="w").grid(row=0, column=1, sticky="w", padx=4)

    ctk.CTkLabel(row, text=sub, font=ctk.CTkFont(size=11),
                 text_color=TEXT_MUTED, anchor="w").grid(row=0, column=2, sticky="w", padx=4)

    if badge:
        bg_c, fg_c = badge_colors
        ctk.CTkLabel(row, text=badge, fg_color=bg_c, text_color=fg_c,
                     corner_radius=4, padx=8,
                     font=ctk.CTkFont(size=10, weight="bold"),
                     height=20).grid(row=0, column=3, padx=(8, 12), pady=6, sticky="e")
        row.columnconfigure(2, weight=1)
    else:
        row.columnconfigure(2, weight=1)


# ── Dashboard Tab ─────────────────────────────────────────────────────────────
class DashboardTab:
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
        self._build()

    # ── Aggregate helpers (raw SQL via existing db cursor) ────────────────────
    def _q(self, sql, params=()):
        """Run a query and return fetchall."""
        self.driver_ctrl.db.cur().execute(sql, params)
        return self.driver_ctrl.db.cur().fetchall()

    def _q1(self, sql, params=()):
        """Run a query and return a single scalar value."""
        self.driver_ctrl.db.cur().execute(sql, params)
        row = self.driver_ctrl.db.cur().fetchone()
        return row[0] if row else 0

    # ── Build ─────────────────────────────────────────────────────────────────
    def _build(self):
        self.parent.columnconfigure(0, weight=1)

        # ── Welcome banner ────────────────────────────────────────────────────
        banner = ctk.CTkFrame(self.parent, fg_color=NAVY, corner_radius=12,
                              border_width=0)
        banner.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")

        stripe = ctk.CTkFrame(banner, fg_color="transparent")
        stripe.pack(fill="x")
        ctk.CTkFrame(stripe, height=3, fg_color=GOLD,     corner_radius=2).pack(fill="x")
        ctk.CTkFrame(stripe, height=2, fg_color=RED_RACE, corner_radius=2).pack(fill="x", pady=(1, 0))

        banner_inner = ctk.CTkFrame(banner, fg_color="transparent")
        banner_inner.pack(fill="x", padx=24, pady=(14, 18))

        ctk.CTkLabel(banner_inner,
                     text="🚗  LTO Dashboard",
                     font=ctk.CTkFont(family="Georgia", size=20, weight="bold"),
                     text_color=GOLD).pack(side="left")

        today_str = date.today().strftime("%B %d, %Y")
        ctk.CTkLabel(banner_inner,
                     text=f"📅  {today_str}",
                     font=ctk.CTkFont(size=12),
                     text_color="#A0AEC0").pack(side="right")

        # ── Refresh button ────────────────────────────────────────────────────
        refresh_row = ctk.CTkFrame(self.parent, fg_color="transparent")
        refresh_row.grid(row=1, column=0, padx=20, pady=(0, 4), sticky="e")
        ctk.CTkButton(refresh_row, text="↺  Refresh", width=100, height=28,
                      fg_color="transparent", hover_color=BORDER,
                      text_color=TEXT_MUTED, border_width=1, border_color=BORDER,
                      corner_radius=8, font=ctk.CTkFont(size=11),
                      command=self._refresh).pack()

        # ── Stat cards row ────────────────────────────────────────────────────
        self._stat_row = ctk.CTkFrame(self.parent, fg_color="transparent")
        self._stat_row.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="ew")
        for i in range(4):
            self._stat_row.columnconfigure(i, weight=1, uniform="stat")

        # ── Middle row: charts ────────────────────────────────────────────────
        mid = ctk.CTkFrame(self.parent, fg_color="transparent")
        mid.grid(row=3, column=0, padx=20, pady=(0, 10), sticky="ew")
        mid.columnconfigure(0, weight=2)
        mid.columnconfigure(1, weight=1)
        self._mid = mid

        # ── Bottom row: recent violations + expiring soon ─────────────────────
        bot = ctk.CTkFrame(self.parent, fg_color="transparent")
        bot.grid(row=4, column=0, padx=20, pady=(0, 20), sticky="ew")
        bot.columnconfigure(0, weight=1)
        bot.columnconfigure(1, weight=1)
        self._bot = bot

        self._refresh()

    def _refresh(self):
        self._build_stat_cards()
        self._build_charts()
        self._build_bottom()

    # ── Stat cards ────────────────────────────────────────────────────────────
    def _build_stat_cards(self):
        for w in self._stat_row.winfo_children():
            w.destroy()

        total_drivers      = self._q1("SELECT COUNT(*) FROM driver")
        total_vehicles     = self._q1("SELECT COUNT(*) FROM vehicle")
        total_registrations= self._q1("SELECT COUNT(*) FROM registration")
        total_violations   = self._q1("SELECT COUNT(*) FROM violation")

        valid_drivers      = self._q1("SELECT COUNT(*) FROM driver WHERE license_status='valid'")
        expired_drivers    = self._q1("SELECT COUNT(*) FROM driver WHERE license_status='expired'")
        active_regs        = self._q1("SELECT COUNT(*) FROM registration WHERE status='active'")
        unpaid_violations  = self._q1("SELECT COUNT(*) FROM violation WHERE status='unpaid'")

        specs = [
            ("🪪", "Total Drivers",       str(total_drivers),
             f"✅ {valid_drivers} valid  ·  ⚠️ {expired_drivers} expired", NAVY),
            ("🚙", "Total Vehicles",      str(total_vehicles),
             f"Linked to {total_drivers} registered drivers", INFO),
            ("📋", "Registrations",       str(total_registrations),
             f"✅ {active_regs} active", SUCCESS),
            ("⚠️", "Violations",          str(total_violations),
             f"🔴 {unpaid_violations} unpaid", DANGER),
        ]

        for i, (icon, label, value, sub, accent) in enumerate(specs):
            card = _stat_card(self._stat_row, icon, label, value,
                              accent=accent, sub=sub)
            card.grid(row=0, column=i, padx=(0 if i == 0 else 8, 0), sticky="ew")

    # ── Charts ────────────────────────────────────────────────────────────────
    def _build_charts(self):
        for w in self._mid.winfo_children():
            w.destroy()

        # ── Left: violation type bar chart ────────────────────────────────────
        left_card = _card(self._mid)
        left_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
        _section_label(left_card, "VIOLATIONS BY TYPE")

        viol_data = self._q(
            "SELECT violation_type, COUNT(*) FROM violation "
            "GROUP BY violation_type ORDER BY COUNT(*) DESC LIMIT 8"
        )
        if viol_data:
            chart = _BarChart(left_card,
                              [(r[0], r[1]) for r in viol_data],
                              color=NAVY)
            chart.pack(fill="both", expand=True, padx=16, pady=(0, 16))
            chart.configure(height=180)
        else:
            ctk.CTkLabel(left_card, text="🏁  No violation data yet.",
                         text_color=TEXT_MUTED, font=ctk.CTkFont(size=12)
                         ).pack(pady=40)

        # ── Right: license status donut ───────────────────────────────────────
        right_card = _card(self._mid)
        right_card.grid(row=0, column=1, padx=(0, 0), sticky="nsew")
        _section_label(right_card, "LICENSE STATUS")

        status_data = self._q(
            "SELECT license_status, COUNT(*) FROM driver "
            "GROUP BY license_status ORDER BY COUNT(*) DESC"
        )
        if status_data:
            donut = _DonutChart(right_card,
                                [(r[0], r[1]) for r in status_data],
                                center_label="drivers")
            donut.pack(fill="both", expand=True, padx=16, pady=(0, 16))
            donut.configure(height=220)
        else:
            ctk.CTkLabel(right_card, text="🏁  No driver data yet.",
                         text_color=TEXT_MUTED, font=ctk.CTkFont(size=12)
                         ).pack(pady=40)

    # ── Bottom panels ─────────────────────────────────────────────────────────
    def _build_bottom(self):
        for w in self._bot.winfo_children():
            w.destroy()

        # ── Left: recent violations ───────────────────────────────────────────
        left_card = _card(self._bot)
        left_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
        _section_label(left_card, "RECENT VIOLATIONS")

        recent = self._q(
            "SELECT v.violation_id, d.full_name, v.violation_type, "
            "       v.violation_date, v.fine_amount, v.status "
            "FROM violation v "
            "LEFT JOIN driver d ON v.driver_id = d.driver_id "
            "ORDER BY v.violation_date DESC LIMIT 6"
        )

        rows_host = ctk.CTkFrame(left_card, fg_color="transparent")
        rows_host.pack(fill="x", padx=16, pady=(0, 14))

        if recent:
            for i, row in enumerate(recent):
                vid, name, vtype, vdate, fine, status = row
                badge_colors = STATUS_COLORS.get(status, ("#F3F4F6", "#374151"))
                _activity_row(
                    rows_host,
                    icon="⚠️",
                    title=name or f"Driver #{row[0]}",
                    sub=f"{vtype}  ·  {vdate}  ·  ₱{fine:,.2f}",
                    badge=status,
                    badge_colors=badge_colors,
                    alt=(i % 2 == 1)
                )
        else:
            ctk.CTkLabel(rows_host, text="🏁  No violations on record.",
                         text_color=TEXT_MUTED, font=ctk.CTkFont(size=12)
                         ).pack(pady=24)

        # ── Right: expiring soon (registrations) ──────────────────────────────
        right_card = _card(self._bot)
        right_card.grid(row=0, column=1, sticky="nsew")
        _section_label(right_card, "EXPIRING SOON  (next 90 days)")

        expiring = self._q(
            "SELECT r.plate_no, v.make, v.model, r.expiry_date, r.status "
            "FROM registration r "
            "JOIN vehicle v ON r.plate_no = v.plate_no "
            "WHERE r.expiry_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 90 DAY) "
            "ORDER BY r.expiry_date ASC LIMIT 6"
        )

        rows_host2 = ctk.CTkFrame(right_card, fg_color="transparent")
        rows_host2.pack(fill="x", padx=16, pady=(0, 14))

        if expiring:
            for i, row in enumerate(expiring):
                plate, make, model, exp_date, status = row
                days_left = (exp_date - date.today()).days
                badge_colors = ("#FEF3C7", "#92400E") if days_left <= 30 else ("#DBEAFE", "#1E40AF")
                _activity_row(
                    rows_host2,
                    icon="📋",
                    title=f"{plate}  —  {make} {model}",
                    sub=f"Expires {exp_date}",
                    badge=f"{days_left}d left",
                    badge_colors=badge_colors,
                    alt=(i % 2 == 1)
                )
        else:
            ctk.CTkLabel(rows_host2,
                         text="✅  No registrations expiring in the next 90 days.",
                         text_color=TEXT_MUTED, font=ctk.CTkFont(size=12),
                         wraplength=260, justify="center").pack(pady=24)