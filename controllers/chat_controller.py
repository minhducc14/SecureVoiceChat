from services.crypto_service import CryptoService
from services.file_service import FileService
from services.auth_service import AuthService
from services.message_service import MessageService
from services.socket_service import SocketService
from services.audio_service import AudioService
from services.notification_service import NotificationService
from models.delete_message import DeleteMessage


class ChatController:
    def users(self):
        return AuthService.users()

    def choose_audio(self):
        return FileService.choose_audio()

    def play_audio(self, path):
        FileService.play_audio(path)

    def save_cipher(self, ciphertext):
        return FileService.save_cipher(ciphertext)

    def encrypt_audio(self, file_path):
        return CryptoService.encrypt_audio(file_path)

    def decrypt_audio(
        self,
        encrypted_file,
        encrypted_key,
        nonce,
        receiver_private_key,
        output_file
    ):
        return CryptoService.decrypt_audio(
            encrypted_file,
            encrypted_key,
            nonce,
            receiver_private_key,
            output_file
        )

    def protect_message(
        self,
        sender_private_key,
        receiver_public_key,
        filename
    ):
        return CryptoService.protect_message(
            sender_private_key,
            receiver_public_key,
            filename
        )

    def verify_signature(
        self,
        ciphertext,
        signature,
        sender_public_key
    ):
        return CryptoService.verify_signature(
            ciphertext,
            signature,
            sender_public_key
        )

    def build_message(
        self,
        sender_id,
        receiver_id,
        filename,
        encrypted_key,
        nonce,
        encrypted_file,
        signature
    ):
        return MessageService.build(
            sender_id,
            receiver_id,
            filename,
            encrypted_key,
            nonce,
            encrypted_file,
            signature
        )

    def save_message(self, message):
        MessageService.save(message)

    def save_received_message(self, message):
        MessageService.save(message)

    def load_chat(self, user1, user2):
        return MessageService.get_chat(user1, user2)

    def update_message_status(
        self,
        filename,
        sender_id,
        status
    ):
        MessageService.update_status(
            filename,
            sender_id,
            status
        )

    def update_read_status(
        self,
        sender_id,
        receiver_id
    ):
        MessageService.update_read_status(
            sender_id,
            receiver_id
        )

    def send_socket(self, message):
        SocketService.send_message(message)

    def send_read_ack(self, ack):
        SocketService.send_read_ack(ack)

    def set_socket_callback(self, callback):
        SocketService.set_callback(callback)

    def set_ack_callback(self, callback):
        SocketService.set_ack_callback(callback)

    def set_read_callback(self, callback):
        SocketService.set_read_callback(callback)

    def set_online_callback(self, callback):
        SocketService.set_online_callback(callback)

    def set_delete_callback(
            self,
            callback
    ):
        SocketService.set_delete_callback(
            callback
        )

    def delete_message(self, message_id):
        MessageService.delete_message(
            message_id
        )

    def send_delete_message(
            self,
            message_id,
            sender_id,
            receiver_id
    ):
        delete = DeleteMessage(
            message_id=message_id,
            sender_id=sender_id,
            receiver_id=receiver_id
        )
        SocketService.send_delete(delete)

    def record_audio(self):
        return AudioService.record(5)

    def notify(
        self,
        master,
        title,
        message
    ):
        NotificationService.notify(
            master,
            title,
            message
        )

    def get_username(
        self,
        user_id
    ):
        return AuthService.get_username(
            user_id
        )
