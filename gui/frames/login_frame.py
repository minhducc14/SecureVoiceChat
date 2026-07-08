import customtkinter as ctk
from gui.frames.base_frame import BaseFrame
from gui.widgets import AppEntry, PrimaryButton, SecondaryButton
from gui.notification import Notification
from controllers.auth_controller import AuthController


class LoginFrame(BaseFrame):
    def __init__(self, master):
        self.controller = AuthController()
        super().__init__(master)
        # Thiết lập nền tối đồng bộ tuyệt đối với hệ thống ChatFrame phía sau
        self.configure(fg_color="#111827")
        self.build_ui()

    def build_ui(self):
        # Card chứa nội dung với bo góc mềm mại và kích thước cố định chuyên nghiệp
        card = ctk.CTkFrame(
            self,
            width=400,
            height=520,
            corner_radius=24,
            fg_color="#1F2937"  # Nổi bật sang trọng trên nền tối
        )
        card.place(relx=0.5, rely=0.5, anchor="center")
        # Đóng băng kích thước card cố định, chống méo layout
        card.pack_propagate(False)

        # --- HEADER SECTION ---
        ctk.CTkLabel(
            card,
            text="🔐 Secure Voice Chat",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(pady=(45, 6))

        ctk.CTkLabel(
            card,
            text="Authentication Required",
            font=("Segoe UI", 13),
            text_color="#9CA3AF"  # Màu xám dịu mắt tinh tế thay cho chữ 'gray' mặc định
        ).pack(pady=(0, 35))

        # --- INPUT FIELDS ---
        self.username = AppEntry(card, "Username")
        self.username.pack(pady=8)

        self.password = AppEntry(card, "Password", password=True)
        self.password.pack(pady=8)

        # --- CHECKBOX ĐƯỢC LÀM ĐẸP ĐỒNG BỘ ---
        self.remember_me = ctk.CTkCheckBox(
            card,
            text="Remember me",
            font=("Segoe UI", 12),
            text_color="#9CA3AF",
            fg_color="#3B82F6",       # Màu xanh công nghệ khi được tích chọn
            hover_color="#2563EB"
        )
        self.remember_me.pack(anchor="w", padx=45, pady=(8, 25))

        # --- ACTIONS BUTTONS ---
        self.login_btn = PrimaryButton(card, "SIGN IN", command=self.login)
        self.login_btn.pack(pady=6)

        self.register_btn = SecondaryButton(
            card, "Create Account", command=self.open_register
        )
        self.register_btn.pack(pady=6)

        # --- FOOTER ---
        footer = ctk.CTkLabel(
            card,
            text="AES-256 | RSA-2048 | End-to-End Encrypted",
            font=("Segoe UI", 11, "italic"),
            text_color="#6B7280"
        )
        footer.pack(side="bottom", pady=25)

    def open_register(self):
        from gui.frames.register_frame import RegisterFrame
        self.master.navigator.show(RegisterFrame)

    def login(self):
        self.login_btn.configure(state="disabled", text="Authenticating...")

        username, password = self.username.get(), self.password.get()
        success, message = self.controller.login(username, password)

        if success:
            Notification.show(self, "Success", message, type="success")
            from gui.frames.chat_frame import ChatFrame
            self.after(800, lambda: self.master.navigator.show(ChatFrame))
        else:
            Notification.show(self, "Access Denied", message, type="error")
            self.login_btn.configure(state="normal", text="SIGN IN")
