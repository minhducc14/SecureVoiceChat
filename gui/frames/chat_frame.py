import os
import customtkinter as ctk
import datetime

from gui.frames.base_frame import BaseFrame
from user_session import UserSession
from controllers.chat_controller import ChatController
from services.socket_service import SocketService
from models.read_ack import ReadAck
from PIL import Image
import customtkinter as ctk
from gui.settings_window import SettingsWindow


class ChatFrame(BaseFrame):
    def __init__(self, master):
        super().__init__(master)

        self.controller = ChatController()

        self.selected_user = None
        self.selected_username = ""

        self.online_users = set()
        self.user_buttons = {}

        self.current_audio = None
        self.encrypted_data = None

        self.current_messages = []

        self.selected_message = None
        self.selected_index = -1
        self.last_decrypted = None

        SocketService.connect()

        SocketService.register_callbacks(
            self.on_socket_message,
            self.on_ack,
            self.on_read,
            self.on_online_status
        )
        SocketService.set_delete_callback(
            self.on_delete_message
        )

        SocketService.client.start_receive()

        self.build_ui()
        self.reload_user_list()

    def build_ui(self):
        # Định cấu hình Grid chuẩn để tránh co giãn hàng/cột không mong muốn
        self.grid_rowconfigure(0, weight=0)  # Header cố định chiều cao
        # Vùng chat & Sidebar co giãn đầy màn hình
        self.grid_rowconfigure(1, weight=1)
        # Thanh Progress Bar cố định phía dưới cùng
        self.grid_rowconfigure(2, weight=0)
        # Label thông báo tiến trình cố định
        self.grid_rowconfigure(3, weight=0)

        # Sidebar cố định chiều rộng (260px)
        self.grid_columnconfigure(0, weight=0)
        # Khung chat tự động co giãn theo cửa sổ
        self.grid_columnconfigure(1, weight=1)

        # 1. KHỞI TẠO BIẾN TÌM KIẾM TRƯỚC (Tránh lỗi đồng bộ)
        self.search_var = ctk.StringVar()

        # --- HEADER (Thanh tiêu đề hiện đại) ---
        self.header = ctk.CTkFrame(
            self,
            height=70,
            corner_radius=0,
            fg_color="#1F2937"
        )
        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.header.grid_propagate(False)

        # Avatar động hiển thị khi click chọn người chat
        self.avatar_label = ctk.CTkLabel(self.header, text="")
        self.avatar_label.pack(side="left", padx=(20, 5))

        title = ctk.CTkLabel(
            self.header,
            text="🔐 Secure Voice Chat",
            font=("Segoe UI", 22, "bold"),
            text_color="white"
        )
        title.pack(side="left", padx=10)

        # Tên người đang nhắn tin cùng (Được khôi phục đúng vị trí để select_user không lỗi)
        self.chat_target = ctk.CTkLabel(
            self.header,
            text="Talking with: None",
            font=("Segoe UI", 14, "italic"),
            text_color="#9CA3AF"
        )
        self.chat_target.pack(side="left", padx=30)

        # Khung chứa các phần tử bên phải Header
        header_right = ctk.CTkFrame(self.header, fg_color="transparent")
        header_right.pack(side="right", padx=20)

        self.my_status = ctk.CTkLabel(
            header_right,
            text="🟢 Online",
            font=("Segoe UI", 13),
            text_color="#4ADE80"
        )
        self.my_status.pack(side="left", padx=10)

        user_label = ctk.CTkLabel(
            header_right,
            text=f"👤 {UserSession.current_user}",
            font=("Segoe UI", 14, "bold"),
            text_color="white"
        )
        user_label.pack(side="left", padx=10)

        self.setting_btn = ctk.CTkButton(
            header_right,
            text="⚙ Settings",
            width=90,
            fg_color="#374151",
            hover_color="#4B5563",
            command=self.open_settings
        )
        self.setting_btn.pack(side="left", padx=5)

        ctk.CTkButton(
            header_right,
            text="Logout",
            width=80,
            fg_color="#EF4444",
            hover_color="#B91C1C",
            command=self.logout
        ).pack(side="left", padx=5)

        # --- SIDEBAR (Danh sách liên hệ tinh tế) ---
        self.sidebar = ctk.CTkFrame(
            self,
            width=260,
            corner_radius=0,
            fg_color="#111827"
        )
        self.sidebar.grid(row=1, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="👥 Contacts",
            font=("Segoe UI", 14, "bold"),
            text_color="#6B7280"
        ).pack(pady=(20, 10), padx=20, anchor="w")

        # Ô nhập tìm kiếm liên hệ
        self.search_entry = ctk.CTkEntry(
            self.sidebar,
            textvariable=self.search_var,
            placeholder_text="Search contact...",
            fg_color="#1F2937",
            border_width=0
        )
        self.search_entry.pack(fill="x", padx=15, pady=(0, 10))
        self.search_var.trace_add("write", self.search_contact)

        # Vùng cuộn danh sách User
        self.user_frame = ctk.CTkScrollableFrame(
            self.sidebar, fg_color="transparent")
        self.user_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # --- CHAT AREA (Cửa sổ hiển thị tin nhắn) ---
        chat = ctk.CTkFrame(self, fg_color="#111827")
        chat.grid(row=1, column=1, sticky="nsew")

        self.chat_scroll = ctk.CTkScrollableFrame(
            chat,
            fg_color="#0F172A",
            corner_radius=10
        )
        self.chat_scroll.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(15, 5)
        )

        toolbar = ctk.CTkFrame(
            chat, height=70, fg_color="#1F2937", corner_radius=10)
        toolbar.pack(fill="x", padx=15, pady=15)
        toolbar.pack_propagate(False)

        self.message_index = ctk.CTkEntry(
            toolbar,
            width=50,
            placeholder_text="#",
            fg_color="#111827",
            border_width=1,
            border_color="#374151"
        )
        self.message_index.pack(side="left", padx=(15, 5), pady=17)

        btns = [
            ("Select", self.select_message, "#374151", "#4B5563"),
            ("🎙 Record", self.record_audio, "#3B82F6", "#2563EB"),
            ("📁 Choose", self.choose_audio, "#374151", "#4B5563"),
            ("📤 Send", self.send_audio, "#10B981", "#059669"),
            ("▶ Play", self.decrypt_latest, "#3B82F6", "#2563EB"),
            ("🗑 Delete", self.delete_selected_message, "#EF4444", "#DC2626")
        ]

        for text, cmd, fg, hover in btns:
            ctk.CTkButton(
                toolbar,
                text=text,
                width=90,
                height=36,
                corner_radius=8,
                fg_color=fg,
                hover_color=hover,
                command=cmd
            ).pack(side="left", padx=5, pady=17)

        self.progress = ctk.CTkProgressBar(
            self,
            width=400,
            progress_color="#3B82F6"
        )
        self.progress.set(0)
        self.progress.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=15,
            pady=(5, 2)
        )
        self.progress.grid_remove()

        self.progress_label = ctk.CTkLabel(
            self,
            text="",
            font=("Segoe UI", 12, "italic"),
            text_color="#9CA3AF"
        )
        self.progress_label.grid(
            row=3,
            column=1,
            pady=(0, 5)
        )
        self.progress_label.grid_remove()

    def show_progress(self, value, text):
        self.progress.grid()
        self.progress_label.grid()
        self.progress.set(value)
        self.progress_label.configure(text=text)
        self.update_idletasks()

    def hide_progress(self):
        self.progress.grid_remove()
        self.progress_label.grid_remove()

    def clear_chat(self):
        for widget in self.chat_scroll.winfo_children():
            widget.destroy()

    def add_system_log(self, text):
        ctk.CTkLabel(
            self.chat_scroll, text=text, font=("Segoe UI", 11, "italic"), text_color="#888888"
        ).pack(pady=4)
        self.scroll_to_bottom()

    def scroll_to_bottom(self):
        def _execute_scroll():
            try:
                # Hỗ trợ an toàn cho cả phiên bản CustomTkinter cũ và mới
                if hasattr(self.chat_scroll, "_parent_canvas"):
                    self.chat_scroll._parent_canvas.yview_moveto(1.0)
                elif hasattr(self.chat_scroll, "_canvas"):
                    self.chat_scroll._canvas.yview_moveto(1.0)
            except Exception:
                pass
        self.after(100, _execute_scroll)

    def refresh_chat(self):
        self.clear_chat()

        for index, message in enumerate(self.current_messages):
            try:
                # 1. Trích xuất dữ liệu an toàn, chống lệch chỉ số cột (IndexError)
                if hasattr(message, "sender_id"):
                    sender_id = message.sender_id
                    filename = message.filename
                    status = str(message.status).lower()
                    deleted = getattr(message, "deleted", False)
                    timestamp = getattr(
                        message, "timestamp", datetime.datetime.now().strftime("%H:%M"))
                elif isinstance(message, (tuple, list)):
                    # Kiểm tra độ dài mảng trước khi truy cập index để không bao giờ bị crash
                    sender_id = message[1] if len(message) > 1 else None
                    filename = message[3] if len(
                        message) > 3 else "Unknown_Audio.wav"
                    timestamp = message[8] if len(
                        message) > 8 else datetime.datetime.now().strftime("%H:%M")
                    status = str(message[9]).lower() if len(
                        message) > 9 else "sent"
                    deleted = message[10] if len(message) > 10 else False
                else:
                    print(
                        f"⚠️ Định dạng tin nhắn không hợp lệ tại vị trí {index}")
                    continue

                if deleted:
                    self.add_system_log(
                        f"[{index + 1}] 🗑 This message was deleted.")
                    continue

                prefix = f"[{index + 1}] "
                if index == self.selected_index:
                    prefix = f"▶ [{index + 1}] "
                display_filename = prefix + filename

                is_mine = (sender_id == UserSession.current_user_id)
                sender_name = "You" if is_mine else self.selected_username

                color = "#2F80ED" if is_mine else "#3A3A3A"
                anchor_side = "e" if is_mine else "w"

                # 2. Xây dựng Layout động (Bỏ ép cứng pack_propagate)
                msg_container = ctk.CTkFrame(
                    self.chat_scroll, fg_color="transparent")
                msg_container.pack(fill="x", padx=10, pady=4)

                inner_frame = ctk.CTkFrame(
                    msg_container, fg_color="transparent")
                inner_frame.pack(anchor=anchor_side)

                # Chống lỗi nếu sender_name trống rỗng rách chuỗi
                avatar_char = sender_name[0].upper() if sender_name else "?"
                avatar = ctk.CTkLabel(
                    inner_frame,
                    text=avatar_char,
                    width=30,
                    height=30,
                    corner_radius=15,
                    fg_color="#555555",
                    text_color="white",
                    font=("Arial", 12, "bold")
                )

                if not is_mine:
                    avatar.pack(side="left", anchor="n", padx=(0, 6))

                # Bong bóng chat tự thích ứng chiều cao theo nội dung bên trong
                bubble = ctk.CTkFrame(
                    inner_frame,
                    fg_color=color,
                    corner_radius=14
                )
                bubble.pack(side="left" if not is_mine else "right",
                            anchor=anchor_side, padx=4)

                ctk.CTkLabel(
                    bubble,
                    text=f"🎤 {display_filename}",
                    anchor="w",
                    font=("Segoe UI", 13)
                ).pack(padx=12, pady=(8, 2), anchor="w")

                status_frame = ctk.CTkFrame(bubble, fg_color="transparent")
                status_frame.pack(fill="x", padx=12, pady=(0, 6))

                time_label = ctk.CTkLabel(
                    status_frame,
                    text=timestamp,
                    font=("Arial", 10),
                    text_color="lightgray"
                )
                time_label.pack(side="left")

                if is_mine:
                    if status == "sent":
                        icon = "✔"
                    elif status == "delivered":
                        icon = "✔✔"
                    elif status == "read":
                        icon = "🟢"
                    else:
                        icon = "🕓"

                    ctk.CTkLabel(
                        status_frame,
                        text=f"{icon} {status.capitalize()}",
                        font=("Arial", 10),
                        text_color="white"
                    ).pack(side="right", padx=(4, 0))

                if is_mine:
                    avatar.pack(side="right", anchor="n", padx=(6, 0))

            except Exception as message_error:
                # Nếu một dòng tin nhắn lỗi cấu trúc, chỉ ghi nhận log chứ không làm sập ứng dụng
                print(f"❌ Lỗi hiển thị tin nhắn thứ {index}: {message_error}")

        self.scroll_to_bottom()

    def reload_user_list(self, keyword=""):
        for widget in self.user_frame.winfo_children():
            widget.destroy()
        self.user_buttons.clear()

        users = self.controller.users()

        for user_id, username in users:

            if keyword and keyword not in username.lower():
                continue

            if int(user_id) == UserSession.current_user_id:
                continue

            uid = int(user_id)

            is_online = uid in self.online_users

            label = (
                f"🟢 {username}\nOnline"
                if is_online
                else f"⚪ {username}\nOffline"
            )

            button = ctk.CTkButton(

                self.user_frame,

                text=label,

                height=50,

                corner_radius=10,

                anchor="w",

                fg_color="#343638",

                hover_color="#4B5563",

                font=("Segoe UI", 13),

                command=lambda u=uid, n=username:
                    self.select_user(u, n)

            )

            button.pack(fill="x", padx=10, pady=5)

            self.user_buttons[uid] = button

    def search_contact(self, *args):

        keyword = self.search_var.get().lower()

        self.reload_user_list(keyword)

    def select_user(self, user_id, username):
        self.selected_user = user_id
        self.selected_username = username
        self.chat_target.configure(text=f"Talking with: {username}")

        avatar = self.load_avatar(username)

        if avatar is not None:
            self.avatar_label.configure(
                image=avatar,
                text=""
            )
            self.avatar_label.image = avatar
        else:
            self.avatar_label.configure(
                image=None,
                text="👤"
            )

        self.current_messages = []

        try:
            self.current_messages = self.controller.load_chat(
                UserSession.current_user_id, self.selected_user)

            if self.current_messages:
                try:
                    self.controller.update_read_status(
                        self.selected_user, UserSession.current_user_id)
                    ack = ReadAck(sender_id=UserSession.current_user_id,
                                  receiver_id=self.selected_user)
                    self.controller.send_read_ack(ack)
                except Exception as status_err:
                    print(
                        f"⚠️ Trục trặc cập nhật trạng thái Đã đọc: {status_err}")

                self.selected_message = self.current_messages[-1]
            else:
                self.selected_message = None
        except Exception as db_err:
            print(f"❌ Lỗi khi tải dữ liệu chat từ Controller: {db_err}")
            self.selected_message = None

        self.refresh_chat()

    def choose_audio(self):
        path = self.controller.choose_audio()
        if not path:
            return
        self.current_audio = path
        self.add_system_log(f"Selected file: {os.path.basename(path)}")

    def send_audio(self):
        if self.selected_user is None:
            self.add_system_log("Please select a user first.")
            return

        if self.current_audio is None:
            self.add_system_log("Please choose a WAV file first.")
            return

        self.show_progress(0, "Preparing...")

        receiver_public_key = f"keys/users/{self.selected_username}_public.pem"
        sender_private_key = f"keys/users/{UserSession.current_user}_private.pem"

        try:
            self.show_progress(0.3, "Encrypting...")
            self.encrypted_data = self.controller.protect_message(
                sender_private_key, receiver_public_key, self.current_audio
            )
            cipher_path = self.controller.save_cipher(
                self.encrypted_data["ciphertext"])

            voice_message = self.controller.build_message(
                sender_id=UserSession.current_user_id,
                receiver_id=self.selected_user,
                filename=os.path.basename(self.current_audio),
                encrypted_key=self.encrypted_data["encrypted_key"],
                nonce=self.encrypted_data["nonce"],
                encrypted_file=cipher_path,
                signature=self.encrypted_data["signature"]
            )

            self.show_progress(0.6, "Saving...")
            self.controller.save_message(voice_message)

            self.show_progress(0.9, "Uploading...")
            self.controller.send_socket(voice_message)
            self.controller.notify(
                self,
                "📤 Sent",
                "Voice message sent."
            )

            self.show_progress(1, "Completed")
            self.after(800, self.hide_progress)

            self.add_system_log("Voice Message encrypted & sent via Socket.")

        except Exception as e:
            self.hide_progress()
            self.add_system_log(f"Error Encryption: {str(e)}")

        self.current_messages = self.controller.load_chat(
            UserSession.current_user_id,
            self.selected_user
        )

        if self.current_messages:
            self.selected_message = self.current_messages[-1]

        self.refresh_chat()

    def decrypt_latest(self):
        if not self.current_messages:
            self.add_system_log("No message found.")
            return

        if self.selected_message is None:
            self.add_system_log("No message selected.")
            return

        message = self.selected_message

        if hasattr(message, "sender_id"):
            filename = message.filename
            encrypted_key = message.encrypted_key
            nonce = message.nonce
            encrypted_file = message.encrypted_file
            signature = message.signature
        else:
            filename = message[3]
            encrypted_key = message[4]
            nonce = message[5]
            encrypted_file = message[6]
            signature = message[7]

        receiver_private_key = f"keys/users/{UserSession.current_user}_private.pem"
        sender_public_key = f"keys/users/{self.selected_username}_public.pem"

        os.makedirs("audio/decrypted", exist_ok=True)
        output_file = os.path.join(
            "audio/decrypted", os.path.basename(filename))

        with open(encrypted_file, "rb") as f:
            ciphertext = f.read()

        self.show_progress(0.3, "Verifying...")
        verified = self.controller.verify_signature(
            ciphertext, signature, sender_public_key)

        if not verified:
            self.hide_progress()
            self.add_system_log("❌ Signature INVALID")
            self.controller.notify(
                self,
                "❌ Verify Failed",
                "Digital signature is invalid."
            )
            return

        self.show_progress(0.7, "Decrypting...")
        self.controller.decrypt_audio(
            encrypted_file, encrypted_key, nonce, receiver_private_key, output_file
        )

        self.last_decrypted = output_file
        self.add_system_log("✅ Signature Verified")
        self.add_system_log(f"Decrypted: {os.path.basename(output_file)}")

        self.show_progress(1, "Playing...")
        self.after(500, self.hide_progress)
        self.controller.play_audio(output_file)
        self.controller.notify(
            self,
            "▶ Playing",
            os.path.basename(output_file)
        )

    def on_socket_message(self, message):
        self.after(0, lambda: self.refresh_after_receive(message))

    def refresh_after_receive(self, message):
        if message.sender_id == self.selected_user:
            self.current_messages = self.controller.load_chat(

                UserSession.current_user_id,

                self.selected_user

            )

            self.selected_message = self.current_messages[-1]

            self.refresh_chat()

            return
        sender_name = self.controller.get_username(
            message.sender_id
        )
        self.controller.notify(
            self,
            "🔔 New Message",
            f"{sender_name} sent a voice message."
        )

    def delete_selected_message(self):
        if self.selected_message is None:
            return

        if hasattr(self.selected_message, "id"):
            message_id = self.selected_message.id
        else:
            message_id = self.selected_message[0]

        self.controller.delete_message(message_id)
        self.controller.send_delete_message(
            message_id,
            UserSession.current_user_id,
            self.selected_user
        )

        self.current_messages = self.controller.load_chat(
            UserSession.current_user_id,
            self.selected_user
        )
        self.refresh_chat()
        self.controller.notify(

            self,

            "🗑 Deleted",

            "Message deleted."

        )

    def select_message(self):
        try:
            index = int(self.message_index.get()) - 1
            if index < 0 or index >= len(self.current_messages):
                self.add_system_log("Invalid message number.")
                return

            self.selected_index = index
            self.selected_message = self.current_messages[index]
            self.refresh_chat()
            self.add_system_log(f"Selected message #{index + 1}")

        except ValueError:
            self.add_system_log("Please enter a valid number.")

    def on_ack(self, ack):
        self.after(0, lambda: self.refresh_after_ack(ack))

    def refresh_after_ack(self, ack):
        self.controller.update_message_status(
            ack.filename, UserSession.current_user_id, "Delivered")

        for msg in self.current_messages:
            if hasattr(msg, "filename"):
                if msg.filename == ack.filename:
                    msg.status = "Delivered"

        self.refresh_chat()

    def on_read(self, ack):
        self.after(0, lambda: self.refresh_after_read(ack))

    def refresh_after_read(self, ack):
        if self.selected_user == ack.sender_id:
            self.current_messages = self.controller.load_chat(
                UserSession.current_user_id, self.selected_user)
            self.refresh_chat()

    def on_online_status(self, status):
        self.after(0, lambda: self.refresh_online(status))

    def refresh_online(self, status):
        if status.online:
            self.online_users.add(status.user_id)
        else:
            self.online_users.discard(status.user_id)
        self.reload_user_list()

    def on_delete_message(self, delete):
        self.after(0, lambda: self.refresh_after_delete(delete))

    def refresh_after_delete(self, delete):
        self.controller.delete_message(delete.message_id)
        if self.selected_user == delete.sender_id:
            self.current_messages = self.controller.load_chat(
                UserSession.current_user_id,
                self.selected_user
            )
            self.refresh_chat()

    def logout(self):
        SocketService.disconnect()

        UserSession.current_user = None
        UserSession.current_user_id = None
        UserSession.public_key = None

        from gui.frames.login_frame import LoginFrame
        self.master.navigator.show(LoginFrame)

    def record_audio(self):
        self.show_progress(0, "Recording...")
        try:
            path = self.controller.record_audio()
            self.current_audio = path

            self.show_progress(1, "Recorded")
            self.after(500, self.hide_progress)

            self.controller.notify(
                self,
                "🎙 Record",
                f"Saved:\n{os.path.basename(path)}"
            )
        except Exception as e:
            self.hide_progress()
            self.controller.notify(
                self,
                "❌ Verify",
                "Invalid Signature"
            )

    def load_avatar(self, username):

        user_path = f"assets/avatars/{username.lower()}.png"
        default_path = "assets/avatars/default.png"

        try:

            if os.path.exists(user_path):

                img = Image.open(user_path)

            elif os.path.exists(default_path):

                img = Image.open(default_path)

            else:

                return None

            return ctk.CTkImage(

                light_image=img,

                dark_image=img,

                size=(40, 40)

            )

        except Exception as e:

            print("Avatar Error:", e)

            return None

    def open_settings(self):
        SettingsWindow(self)
