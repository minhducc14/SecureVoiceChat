from network.client import SocketClient
from user_session import UserSession


class SocketService:

    client = None

    # ==========================
    # Connection
    # ==========================

    @classmethod
    def connect(cls):

        if cls.client is not None:
            return

        cls.client = SocketClient()

        cls.client.connect()

        cls.client.start_receive()

        print("Current user ID =", UserSession.current_user_id)

        cls.client.send_user_id(
            UserSession.current_user_id
        )

        print("User ID sent.")

    @classmethod
    def disconnect(cls):

        if cls.client:

            try:
                cls.client.close()
            except:
                pass

            cls.client = None

    # Send

    @classmethod
    def send_message(cls, message):

        if cls.client:

            cls.client.send_message(message)

    @classmethod
    def send_read_ack(cls, ack):

        if cls.client:

            cls.client.send_message(ack)

    # ==========================
    # Callbacks
    # ==========================

    @classmethod
    def set_callback(cls, callback):

        if cls.client:

            cls.client.set_callback(callback)

    @classmethod
    def set_ack_callback(cls, callback):

        if cls.client:

            cls.client.set_ack_callback(callback)

    @classmethod
    def set_read_callback(cls, callback):

        if cls.client:

            cls.client.set_read_callback(callback)

    @classmethod
    def set_online_callback(cls, callback):

        print("SocketService.set_online_callback()")

        if cls.client:
            print("Client exists")
            cls.client.set_online_callback(callback)
        else:
            print("Client = None")

    @classmethod
    def register_callbacks(
        cls,
        on_message,
        on_ack,
        on_read,
        on_online
    ):

        if cls.client:

            cls.client.set_callback(on_message)

            cls.client.set_ack_callback(on_ack)

            cls.client.set_read_callback(on_read)

            cls.client.set_online_callback(on_online)

    @classmethod
    def set_delete_callback(cls, callback):

        if cls.client:

            cls.client.set_delete_callback(callback)

    @classmethod
    def send_delete(cls, delete_message):
        if cls.client:
            cls.client.send_message(delete_message)

    @classmethod
    def send_delete(cls, delete):
        if cls.client:
            cls.client.send_message(delete)
