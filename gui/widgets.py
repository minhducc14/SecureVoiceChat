import customtkinter as ctk


class UIConstants:
    PRIMARY_COLOR = "#3B82F6"
    SECONDARY_COLOR = "#6B7280"
    CORNER_RADIUS = 8
    FONT_MAIN = ("Segoe UI", 14)
    FONT_BOLD = ("Segoe UI Bold", 14)


class PrimaryButton(ctk.CTkButton):
    def __init__(self, master, text, **kwargs):
        super().__init__(
            master, text=text, **kwargs,
            height=42,
            corner_radius=UIConstants.CORNER_RADIUS,
            fg_color=UIConstants.PRIMARY_COLOR,
            font=UIConstants.FONT_BOLD
        )


class SecondaryButton(ctk.CTkButton):
    def __init__(self, master, text, **kwargs):
        super().__init__(
            master, text=text, **kwargs,
            height=40,
            corner_radius=UIConstants.CORNER_RADIUS,
            fg_color="transparent",
            border_width=1,
            border_color=UIConstants.SECONDARY_COLOR,
            font=UIConstants.FONT_MAIN
        )


class AppEntry(ctk.CTkEntry):
    def __init__(self, master, placeholder, password=False, **kwargs):
        super().__init__(
            master, **kwargs,
            width=340,
            height=40,
            placeholder_text=placeholder,
            show="●" if password else "",  # Dùng ký tự tròn hiện đại hơn
            font=UIConstants.FONT_MAIN
        )
