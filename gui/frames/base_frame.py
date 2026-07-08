import customtkinter as ctk


class BaseFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            corner_radius=15,    # Bo góc mềm mại hơn
            fg_color="#FFFFFF",   # Nền trắng sạch sẽ (hoặc màu rất nhạt)
            border_width=1,       # Đường viền mỏng tạo chiều sâu
            border_color="#E5E7EB",
            **kwargs
        )

        self.master = master

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def add_padding(self, padx=20, pady=20):
        """Helper để thêm khoảng cách chuẩn cho các frame con."""
        self.configure(padx=padx, pady=pady)
