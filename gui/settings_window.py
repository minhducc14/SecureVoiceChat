import customtkinter as ctk
from utils.settings import load, save


class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Settings")
        self.geometry("450x450")
        self.resizable(False, False)

        # Load cài đặt hiện tại
        self.current_settings = load()
        self._build_ui()

    def _build_ui(self):
        # Container chính để tạo lề
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 1. Appearance Section
        self._create_section_label(main_frame, "Appearance")
        self.mode = ctk.StringVar(
            value=self.current_settings.get("theme", "Light"))

        row1 = ctk.CTkFrame(main_frame, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(row1, text="Theme:").pack(side="left", padx=5)
        ctk.CTkOptionMenu(row1, values=[
                          "Light", "Dark"], variable=self.mode, command=self.change_mode).pack(side="right")

        row2 = ctk.CTkFrame(main_frame, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(row2, text="Font Size:").pack(side="left", padx=5)
        self.font_menu = ctk.CTkOptionMenu(
            row2, values=["12", "14", "16", "18"])
        self.font_menu.set(str(self.current_settings["font_size"]))
        self.font_menu.pack(side="right")

        # 2. Preferences Section
        self._create_section_label(main_frame, "Preferences")
        self.notification_var = ctk.BooleanVar(
            value=self.current_settings["notification"])
        self.auto_var = ctk.BooleanVar(
            value=self.current_settings["auto_play"])
        self.verify_var = ctk.BooleanVar(
            value=self.current_settings["verify_signature"])
        self.temp_var = ctk.BooleanVar(
            value=self.current_settings["delete_temp"])

        self._create_checkbox(
            main_frame, "Enable Popup Notification", self.notification_var)
        self._create_checkbox(
            main_frame, "Auto play after decrypt", self.auto_var)
        self._create_checkbox(
            main_frame, "Verify Digital Signature", self.verify_var)
        self._create_checkbox(
            main_frame, "Delete decrypted audio on exit", self.temp_var)

        # Save Button
        ctk.CTkButton(main_frame, text="Save Settings",
                      command=self.save_setting, height=40).pack(pady=(30, 0))

    def _create_section_label(self, parent, text):
        ctk.CTkLabel(parent, text=text, font=("Arial", 14, "bold")
                     ).pack(anchor="w", pady=(0, 10))

    def _create_checkbox(self, parent, text, variable):
        ctk.CTkCheckBox(parent, text=text, variable=variable).pack(
            anchor="w", pady=6)

    def change_mode(self, mode):
        ctk.set_appearance_mode(mode)
        save({"theme": mode})

    def save_setting(self):
        save({
            "theme": self.mode.get(),
            "font_size": int(self.font_menu.get()),
            "notification": self.notification_var.get(),
            "auto_play": self.auto_var.get(),
            "verify_signature": self.verify_var.get(),
            "delete_temp": self.temp_var.get()
        })
        self.destroy()
