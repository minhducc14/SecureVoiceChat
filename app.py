import customtkinter as ctk

from gui.theme import *
from gui.app_window import AppWindow
from utils.settings import load
from gui.frames.login_frame import LoginFrame
from database.db import create_tables
from services.socket_service import SocketService

config = load()

# Đã sửa ở đây: thêm ctk.
ctk.set_appearance_mode(config["theme"])

create_tables()

app = AppWindow()


def on_closing():
    print("[-] Đang dọn dẹp và thoát ứng dụng...")
    try:
        if SocketService.client:
            SocketService.client.close()
    except Exception as e:
        print(f"Lỗi khi đóng socket: {e}")

    app.destroy()


app.protocol("WM_DELETE_WINDOW", on_closing)

app.navigator.show(LoginFrame)

app.mainloop()
