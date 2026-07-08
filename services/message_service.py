from datetime import datetime

from models.voice_message import VoiceMessage
from database.message_repository import (
    save_message,
    load_messages
)
from database.message_repository import (
    save_message,
    load_messages,
    update_status,
    update_read_status,
    delete_message
)


class MessageService:

    @staticmethod
    def build(
            sender_id,
            receiver_id,
            filename,
            encrypted_key,
            nonce,
            encrypted_file,
            signature
    ):

        return VoiceMessage(

            sender_id=sender_id,

            receiver_id=receiver_id,

            filename=filename,

            encrypted_key=encrypted_key,

            nonce=nonce,

            encrypted_file=encrypted_file,

            signature=signature,

            timestamp=datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )

    @staticmethod
    def save(message):
        save_message(message)

    @staticmethod
    def get_chat(user1, user2):

        return load_messages(
            user1,
            user2
        )

    @staticmethod
    def update_status(filename, sender_id, status):

        update_status(
            filename,
            sender_id,
            status
        )

    @staticmethod
    def update_read_status(
            sender_id,
            receiver_id
    ):

        update_read_status(
            sender_id,
            receiver_id
        )

    @staticmethod
    def delete_message(message_id):
        delete_message(message_id)
