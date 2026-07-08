import customtkinter as ctk

# Thiết lập theme tổng thể
ctk.set_appearance_mode("Dark")  # Dark mode mặc định luôn chuyên nghiệp hơn
ctk.set_default_color_theme("blue")

# Kích thước màn hình
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 600

# Bảng màu hiện đại (Tailwind CSS Palette)


class Colors:
    PRIMARY = "#3B82F6"      # Xanh dương hiện đại
    PRIMARY_HOVER = "#2563EB"
    BG_DARK = "#111827"      # Nền tối sâu
    SURFACE = "#1F2937"      # Nền khung hình
    TEXT_MAIN = "#F9FAFB"    # Trắng sáng
    TEXT_MUTED = "#9CA3AF"   # Xám nhẹ
    SUCCESS = "#10B981"      # Xanh lá dịu
    DANGER = "#EF4444"       # Đỏ cam hiện đại
    BORDER = "#374151"       # Viền mỏng


# Font chữ chuẩn (Dùng font hệ thống để hiển thị sắc nét)
FONT_MAIN = ("Segoe UI", 14)
FONT_BOLD = ("Segoe UI Bold", 14)
FONT_HEADER = ("Segoe UI Semibold", 20)
