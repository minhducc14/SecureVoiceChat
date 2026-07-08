import customtkinter as ctk


class Notification(ctk.CTkToplevel):
    def __init__(self, master, title, message, type="info"):
        super().__init__(master)

        # Cấu hình cửa sổ không viền
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-alpha", 0.0)  # Bắt đầu ẩn để tạo hiệu ứng fade-in

        # Phân loại màu sắc
        colors = {"info": "#3B8ED0", "success": "#2CC985", "error": "#FF5959"}
        color = colors.get(type, "#3B8ED0")

        self.configure(fg_color=color)
        self.geometry(self._calc_geometry(master))

        # Container chính
        container = ctk.CTkFrame(self, fg_color="#2B2B2B", corner_radius=10)
        container.pack(fill="both", expand=True, padx=2, pady=2)

        # Title
        ctk.CTkLabel(container, text=title, font=("Segoe UI", 14, "bold"), text_color=color).pack(
            anchor="w", padx=15, pady=(10, 0)
        )
        # Message
        ctk.CTkLabel(container, text=message, font=("Segoe UI", 12), justify="left", wraplength=250).pack(
            anchor="w", padx=15, pady=(2, 10)
        )

        self._fade_in()
        self.after(2500, self._fade_out)

    def _calc_geometry(self, master):
        master.update_idletasks()
        # Hiển thị ở góc dưới bên phải màn hình hoặc cửa sổ chính
        x = master.winfo_rootx() + master.winfo_width() - 310
        y = master.winfo_rooty() + master.winfo_height() - 100
        return f"300x80+{x}+{y}"

    def _fade_in(self, alpha=0.0):
        if alpha <= 0.95:
            self.attributes("-alpha", alpha)
            self.after(20, lambda: self._fade_in(alpha + 0.1))

    def _fade_out(self):
        alpha = self.attributes("-alpha")
        if alpha > 0:
            self.attributes("-alpha", alpha - 0.1)
            self.after(20, self._fade_out)
        else:
            self.destroy()

    @staticmethod
    def show(master, title, message, type="info"):
        Notification(master, title, message, type)
