import customtkinter as ctk

from gui.theme import WINDOW_WIDTH, WINDOW_HEIGHT
from gui.navigation import NavigationManager


class AppWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Secure Voice Chat")

        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self.resizable(False, False)

        # Navigation của toàn bộ ứng dụng
        self.navigator = NavigationManager(self)
