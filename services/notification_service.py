import customtkinter as ctk


class NotificationService:
    @staticmethod
    def notify(master, title, message):
        popup = ctk.CTkToplevel(master)

        popup.overrideredirect(True)

        popup.attributes("-topmost", True)

        popup.configure(
            fg_color="#1F2937"
        )
        screen_w = popup.winfo_screenwidth()
        screen_h = popup.winfo_screenheight()
        x = screen_w - 340
        y = screen_h - 150
        popup.geometry(
            f"320x90+{x}+{screen_h}"
        )
        for yy in range(screen_h, y, -10):
            popup.geometry(
                f"320x90+{x}+{yy}"
            )

            popup.update()
        title_label = ctk.CTkLabel(
            popup,
            text="🔔 New Voice Message",
            font=("Segoe UI", 16, "bold"),
            text_color="#4ADE80"
        )
        title_label.pack(
            pady=(10, 2)
        )
        msg_label = ctk.CTkLabel(
            popup,
            text=message,
            text_color="white",
            wraplength=280
        )
        msg_label.pack()
        popup.after(
            3000,
            popup.destroy
        )
