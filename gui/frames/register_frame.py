import customtkinter as ctk
from gui.frames.base_frame import BaseFrame
from gui.widgets import AppEntry, PrimaryButton, SecondaryButton
from gui.notification import Notification
from controllers.auth_controller import AuthController


class RegisterFrame(BaseFrame):
    def __init__(self, master):
        self.controller = AuthController()
        super().__init__(master)
        # Thiết lập nền tối sâu đồng bộ tuyệt đối với hệ thống
        self.configure(fg_color="#111827")
        self.build_ui()

    def build_ui(self):
        # Card chứa nội dung với bo góc lớn mịn màng và kích thước tỷ lệ vàng
        card = ctk.CTkFrame(
            self,
            width=400,
            height=560,  # Chiều cao tối ưu cho 3 ô nhập liệu đầy đủ khoảng thở UX
            corner_radius=24,
            fg_color="#1F2937"  # Nền xám Slate công nghệ cao
        )
        card.place(relx=0.5, rely=0.5, anchor="center")
        # Đóng băng kích thước card cố định, chống giật khung hình
        card.pack_propagate(False)

        # --- HEADER SECTION ---
        ctk.CTkLabel(
            card,
            text="📝 Create Account",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(pady=(45, 6))

        ctk.CTkLabel(
            card,
            text="Join our secure encrypted network",
            font=("Segoe UI", 13),
            text_color="#9CA3AF"  # Màu xám dịu mắt chuẩn thiết kế hiện đại
        ).pack(pady=(0, 30))

        # --- INPUT FIELDS ---
        self.username = AppEntry(card, "Username")
        self.username.pack(pady=8)

        self.password = AppEntry(card, "Password", password=True)
        self.password.pack(pady=8)

        self.confirm = AppEntry(card, "Confirm Password", password=True)
        self.confirm.pack(pady=8)

        # --- ACTIONS BUTTONS ---
        self.register_btn = PrimaryButton(
            card, "REGISTER", command=self.register
        )
        self.register_btn.pack(pady=(30, 12))

        self.back_btn = SecondaryButton(
            card, "Back to Login", command=self.back_login
        )
        self.back_btn.pack(pady=4)

        # --- FOOTER ---
        footer = ctk.CTkLabel(
            card,
            text="AES-256 • RSA-2048 • SQLite",
            font=("Segoe UI", 11, "italic"),
            text_color="#6B7280"  # Màu xám trầm tinh tế cho thông tin phụ thuật toán
        )
        footer.pack(side="bottom", pady=25)

    def back_login(self):
        from gui.frames.login_frame import LoginFrame
        self.master.navigator.show(LoginFrame)

    def register(self):
        # Kiểm tra logic trước khi gọi controller
        password, confirm = self.password.get(), self.confirm.get()

        if password != confirm:
            Notification.show(
                self, "Error", "Passwords do not match.", type="error"
            )
            return

        # UI Loading State: Nút mờ đi và đổi chữ để tạo hiệu ứng xử lý chuyên nghiệp
        self.register_btn.configure(state="disabled", text="Registering...")

        success, message = self.controller.register(
            self.username.get(), password
        )

        if success:
            Notification.show(
                self, "Success", "Account created successfully!", type="success"
            )
            self.after(800, self.back_login)
        else:
            Notification.show(self, "Error", message, type="error")
            # Trả lại trạng thái bình thường nếu đăng ký lỗi
            self.register_btn.configure(state="normal", text="REGISTER")
