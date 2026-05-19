import customtkinter as ctk
from controllers.driver_controller import DriverController
from controllers.vehicle_controller import VehicleController
from controllers.registration_controller import RegistrationController
from controllers.violation_controller import ViolationController
from views.driver_tab import DriverTab
from views.vehicle_tab import VehicleTab
from views.registration_tab import RegistrationTab
from views.violation_tab import ViolationTab
from views.reports_tab import ReportsTab

# ── Theme ────────────────────────────────────────────────────────────────────
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
ctk.set_widget_scaling(1.5)   # scales all widgets
ctk.set_window_scaling(1.5)   # scales the window itself

# ── Design tokens (used across all tabs via import) ──────────────────────────
NAVY        = "#1B2A4A"
NAVY_HOVER  = "#243659"
GOLD        = "#F5A623"
GOLD_HOVER  = "#E09515"
BG          = "#F4F6FA"
SURFACE     = "#FFFFFF"
TEXT        = "#2D3748"
TEXT_MUTED  = "#718096"
BORDER      = "#E2E8F0"
SUCCESS     = "#2ECC71"
DANGER      = "#E74C3C"
WARNING     = "#F39C12"
SIDEBAR_W   = 200

class MainWindow:
    root: ctk.CTk

    def __init__(
        self,
        driver_ctrl: DriverController,
        vehicle_ctrl: VehicleController,
        registration_ctrl: RegistrationController,
        violation_ctrl: ViolationController,
    ):
        self.driver_ctrl       = driver_ctrl
        self.vehicle_ctrl      = vehicle_ctrl
        self.registration_ctrl = registration_ctrl
        self.violation_ctrl    = violation_ctrl

        self.root = ctk.CTk()
        self.root.tk.call('tk', 'scaling', 2.0)
        self.root.title("LTO Information Management System")
        self.root.geometry("1280x800")
        self.root.configure(fg_color=BG)
        self.root.resizable(True, True)

        self._build_layout()
        self._build_sidebar()
        self._build_content_area()
        self._show_tab("Drivers")   # default tab

    def _on_scale_change(self, value):
        ctk.set_widget_scaling(value)
        ctk.set_window_scaling(value)

    # ── Layout skeleton ───────────────────────────────────────────────────────
    def _build_layout(self):
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

    # ── Sidebar ───────────────────────────────────────────────────────────────
    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self.root, width=SIDEBAR_W, fg_color=NAVY, corner_radius=0
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.columnconfigure(0, weight=1)

        # ── Logo / title block ------------------------------------------------
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.grid(row=0, column=0, padx=16, pady=(28, 8), sticky="ew")

        ctk.CTkLabel(
            logo_frame,
            text="🚗",
            font=ctk.CTkFont(size=32),
            text_color=GOLD,
        ).pack(anchor="center")

        ctk.CTkLabel(
            logo_frame,
            text="LTO",
            font=ctk.CTkFont(family="Georgia", size=22, weight="bold"),
            text_color=GOLD,
        ).pack(anchor="center")

        ctk.CTkLabel(
            logo_frame,
            text="Management System",
            font=ctk.CTkFont(size=10),
            text_color="#A0AEC0",
            wraplength=SIDEBAR_W - 32,
            justify="center",
        ).pack(anchor="center")

        # ── Divider -----------------------------------------------------------
        ctk.CTkFrame(
            self.sidebar, height=1, fg_color="#2D4068"
        ).grid(row=1, column=0, sticky="ew", padx=16, pady=(8, 16))

        # ── Nav buttons ------------------------------------------------------
        nav_items = [
            ("🪪  Drivers",       "Drivers"),
            ("🚙  Vehicles",      "Vehicles"),
            ("📋  Registrations", "Registrations"),
            ("⚠️  Violations",    "Violations"),
            ("📊  Reports",       "Reports"),
        ]
        self._nav_buttons: dict[str, ctk.CTkButton] = {}
        for i, (label, key) in enumerate(nav_items):
            btn = ctk.CTkButton(
                self.sidebar,
                text=label,
                anchor="w",
                font=ctk.CTkFont(size=13),
                fg_color="transparent",
                text_color="#CBD5E0",
                hover_color=NAVY_HOVER,
                height=42,
                corner_radius=8,
                command=lambda k=key: self._show_tab(k),
            )
            btn.grid(row=i + 2, column=0, padx=10, pady=2, sticky="ew")
            self._nav_buttons[key] = btn

        # ── Scale control ─────────────────────────────────────────────────────────
        ctk.CTkLabel(
            self.sidebar,
            text="UI Scale",
            font=ctk.CTkFont(size=10),
            text_color="#4A5568",
        ).grid(row=19, column=0, pady=(0, 2))

        self.scale_slider = ctk.CTkSlider(
            self.sidebar,
            from_=1.0,
            to=2.0,
            number_of_steps=10,
            command=self._on_scale_change,
            button_color=GOLD,
            button_hover_color="#E09515",
            progress_color=GOLD,
            fg_color="#2D4068",
        )
        self.scale_slider.set(1.5)  # default
        self.scale_slider.grid(row=20, column=0, padx=16, pady=(0, 8), sticky="ew")

        # ── Version footer ----------------------------------------------------
        self.sidebar.rowconfigure(20, weight=1)
        ctk.CTkLabel(
            self.sidebar,
            text="v1.0.0  •  CMSC 127",
            font=ctk.CTkFont(size=9),
            text_color="#4A5568",
        ).grid(row=21, column=0, pady=(0, 14))

    # ── Content area ──────────────────────────────────────────────────────────
    def _build_content_area(self):
        self.content_area = ctk.CTkFrame(
            self.root, fg_color=BG, corner_radius=0
        )
        self.content_area.grid(row=0, column=1, sticky="nsew")
        self.content_area.columnconfigure(0, weight=1)
        self.content_area.rowconfigure(1, weight=1)

        # ── Top header bar ----------------------------------------------------
        self.header_bar = ctk.CTkFrame(
            self.content_area, fg_color=SURFACE, height=56, corner_radius=0
        )
        self.header_bar.grid(row=0, column=0, sticky="ew")
        self.header_bar.grid_propagate(False)
        self.header_bar.columnconfigure(1, weight=1)

        ctk.CTkFrame(
            self.header_bar, width=4, height=28,
            fg_color=GOLD, corner_radius=2
        ).grid(row=0, column=0, padx=(20, 10), pady=14)

        self.header_label = ctk.CTkLabel(
            self.header_bar,
            text="Drivers",
            font=ctk.CTkFont(family="Georgia", size=18, weight="bold"),
            text_color=NAVY,
        )
        self.header_label.grid(row=0, column=1, sticky="w")

        # thin gold underline on header
        ctk.CTkFrame(
            self.content_area, height=2, fg_color=GOLD, corner_radius=0
        ).grid(row=0, column=0, sticky="sew")

        # ── Scrollable page container -----------------------------------------
        self.page_container = ctk.CTkScrollableFrame(
            self.content_area, fg_color=BG, corner_radius=0,
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=TEXT_MUTED,
        )
        self.page_container.grid(row=1, column=0, sticky="nsew")
        self.page_container.columnconfigure(0, weight=1)

        # ── Lazily instantiate tab views --------------------------------------
        self._tab_instances: dict = {}
        self._tab_frames:    dict = {}
        self._tab_builders = {
            "Drivers":       lambda f: DriverTab(f, self.driver_ctrl),
            "Vehicles":      lambda f: VehicleTab(f, self.vehicle_ctrl),
            "Registrations": lambda f: RegistrationTab(f, self.registration_ctrl),
            "Violations":    lambda f: ViolationTab(f, self.violation_ctrl),
            "Reports":       lambda f: ReportsTab(
                f,
                self.driver_ctrl,
                self.vehicle_ctrl,
                self.registration_ctrl,
                self.violation_ctrl,
            ),
        }

    # ── Tab switching ─────────────────────────────────────────────────────────
    def _show_tab(self, key: str):
        # Hide all existing frames
        for frame in self._tab_frames.values():
            frame.grid_remove()

        # Build tab lazily on first visit
        if key not in self._tab_frames:
            frame = ctk.CTkFrame(
                self.page_container, fg_color="transparent", corner_radius=0
            )
            frame.grid(row=0, column=0, sticky="nsew")
            frame.columnconfigure(0, weight=1)
            self._tab_frames[key] = frame
            self._tab_instances[key] = self._tab_builders[key](frame)
        else:
            self._tab_frames[key].grid()

        # Update header label
        self.header_label.configure(text=key)

        # Update nav button highlights
        for k, btn in self._nav_buttons.items():
            if k == key:
                btn.configure(fg_color=GOLD, text_color=NAVY)
            else:
                btn.configure(fg_color="transparent", text_color="#CBD5E0")

        self._active_tab = key

    def start(self):
        self.root.mainloop()