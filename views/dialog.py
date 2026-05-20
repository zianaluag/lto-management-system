import customtkinter as ctk

class CTkDialog(ctk.CTkToplevel):
    """Styled replacement for tkinter.messagebox"""

    ICONS = {"error": "✕", "success": "✓", "warning": "⚠", "question": "?"}
    ICON_COLORS = {
        "error":    "#E74C3C",
        "success":  "#2ECC71",
        "warning":  "#F39C12",
        "question": "#2563EB",
    }

    def __init__(self, title: str, message: str,
                kind: str = "error", ask: bool = False):
        super().__init__()

        self.result = False

        self.title(title)
        self.resizable(False, False)
        self.configure(fg_color="#FFFFFF")
        self.attributes("-topmost", True)

        self._build(message, kind, ask)

        # IMPORTANT: force window to exist before grab
        self.update_idletasks()
        self.after(0, self._activate)

        self.wait_window()

    def _center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    def _build(self, message, kind, ask):
        # icon + message row
        top = ctk.CTkFrame(self, fg_color="#F4F6FA", corner_radius=0)
        top.pack(fill="x", padx=0, pady=0)

        icon_color = self.ICON_COLORS.get(kind, "#2D3748")
        ctk.CTkLabel(
            top,
            text=self.ICONS.get(kind, "!"),
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="white",
            fg_color=icon_color,
            width=56, height=56,
            corner_radius=28,
        ).pack(side="left", padx=(24, 16), pady=24)

        ctk.CTkLabel(
            top,
            text=message,
            font=ctk.CTkFont(size=14),
            text_color="#2D3748",
            wraplength=280,
            justify="left",
            anchor="w",
        ).pack(side="left", padx=(0, 24), pady=24)

        # divider
        ctk.CTkFrame(self, height=1, fg_color="#E2E8F0").pack(fill="x")

        # button row
        btn_row = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=0)
        btn_row.pack(fill="x", padx=20, pady=16)

        if ask:
            ctk.CTkButton(
                btn_row, text="Cancel", width=100, height=36,
                fg_color="transparent", hover_color="#F4F6FA",
                text_color="#718096", border_width=1, border_color="#E2E8F0",
                corner_radius=8,
                command=self._no,
            ).pack(side="right", padx=(8, 0))
            ctk.CTkButton(
                btn_row, text="Yes", width=100, height=36,
                fg_color=icon_color, hover_color=self._darken(icon_color),
                text_color="white", corner_radius=8,
                command=self._yes,
            ).pack(side="right")
        else:
            ctk.CTkButton(
                btn_row, text="OK", width=100, height=36,
                fg_color=icon_color, hover_color=self._darken(icon_color),
                text_color="white", corner_radius=8,
                command=self.destroy,
            ).pack(side="right")

    def _yes(self): self.result = True;  self.destroy()
    def _no(self):  self.result = False; self.destroy()

    def _activate(self):
        self.attributes("-topmost", False)
        self.deiconify()
        self.lift()
        self.focus_force()
        self.grab_set()
        self.after(50, self._center)

    @staticmethod
    def _darken(hex_color: str) -> str:
        r, g, b = int(hex_color[1:3],16), int(hex_color[3:5],16), int(hex_color[5:7],16)
        return f"#{max(r-30,0):02x}{max(g-30,0):02x}{max(b-30,0):02x}"


# module-level helpers (drop-in replacements for tkinter.messagebox)
# order is (title, message) to match messagebox.showerror(title, message)
def show_error(title: str, message: str | None = None):
    if message is None:
        # called with a single argument, treat as message
        CTkDialog("Error", title, kind="error")
    else:
        CTkDialog(title, message, kind="error")

def show_success(title: str, message: str | None = None):
    if message is None:
        CTkDialog("Success", title, kind="success")
    else:
        CTkDialog(title, message, kind="success")

def show_warning(title: str, message: str | None = None):
    if message is None:
        CTkDialog("Warning", title, kind="warning")
    else:
        CTkDialog(title, message, kind="warning")

def show_confirm(title: str, message: str | None = None) -> bool:
    if message is None:
        d = CTkDialog("Confirm", title, kind="question", ask=True)
    else:
        d = CTkDialog(title, message, kind="question", ask=True)
    return d.result