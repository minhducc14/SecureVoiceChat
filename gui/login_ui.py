import customtkinter as ctk
from gui.theme import *


class LoginWindow:
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("Secure Voice Chat")
        self.window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.window.resizable(False, False)

        # Thiết lập theme mặc định (Dark mode nhìn chuyên nghiệp hơn)
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.build_ui()

    def _create_entry(self, master, placeholder, show=None):
        """Helper để tránh lặp code khi tạo các ô nhập liệu."""
        return ctk.CTkEntry(
            master,
            width=320,
            height=45,
            placeholder_text=placeholder,
            show=show,
            font=("Segoe UI", 14)
        )

    def build_ui(self):
        # Sử dụng grid để căn giữa khung hình hoàn hảo
        self.window.grid_columnconfigure(0, weight=1)
        self.window.grid_rowconfigure(0, weight=1)

        # Main frame: Bo góc và shadow nhẹ
        self.frame = ctk.CTkFrame(
            self.window, width=400, height=450, corner_radius=20)
        self.frame.grid(row=0, column=0, padx=20, pady=20)
        self.frame.grid_propagate(False)  # Cố định kích thước frame

        # Header
        ctk.CTkLabel(self.frame, text="Welcome Back", font=(
            "Segoe UI Semibold", 22)).pack(pady=(40, 5))
        ctk.CTkLabel(self.frame, text="Please login to your account", font=(
            "Segoe UI", 12), text_color="gray").pack(pady=(0, 30))

        # Inputs
        self.username = self._create_entry(self.frame, "Username")
        self.username.pack(pady=10)

        self.password = self._create_entry(self.frame, "Password", show="●")
        self.password.pack(pady=10)

        # Buttons
        self.login_btn = ctk.CTkButton(
            self.frame, text="Login", width=320, height=45, font=("Segoe UI Bold", 14))
        self.login_btn.pack(pady=(30, 15))

        self.register_btn = ctk.CTkButton(
            self.frame, text="Create new account",
            width=320, height=40,
            fg_color="transparent", border_width=1,
            font=("Segoe UI", 12)
        )
        self.register_btn.pack()

    def run(self):
        self.window.mainloop()
