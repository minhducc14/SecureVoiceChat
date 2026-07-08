import socket
import pickle
import threading
import io
import traceback
from models.socket_ack import SocketAck
from models.read_ack import ReadAck
from models.online_status import OnlineStatus
from models.delete_message import DeleteMessage

HOST = "127.0.0.1"
PORT = 5000


class SocketClient:
    def __init__(self):
        self.client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
        self.is_running = False
        self.on_message = None
        self.on_ack = None
        self.on_read = None
        self.on_online = None
        self.on_delete = None

    def connect(self):
        self.client.connect((HOST, PORT))
        self.is_running = True

    def start_receive(self):
        threading.Thread(
            target=self.receive_loop,
            daemon=True
        ).start()

    def close(self):
        self.is_running = False
        try:
            self.client.close()
        except Exception:
            pass

    def send_user_id(self, user_id):
        self.client.sendall(
            str(user_id).encode()
        )

    def send_message(self, message):
        data = pickle.dumps(message)
        self.client.sendall(data)

    def receive_loop(self):
        while self.is_running:
            try:
                data = self.client.recv(5 * 1024 * 1024)
                if not data:
                    break

                data_stream = io.BytesIO(data)

                while data_stream.tell() < len(data):
                    try:
                        message = pickle.load(data_stream)

                        if isinstance(message, ReadAck):
                            if self.on_read:
                                self.on_read(message)
                            continue

                        if isinstance(message, OnlineStatus):
                            print("Receive OnlineStatus",
                                  message.user_id, message.online)
                            print("Callback =", self.on_online)
                            if self.on_online:
                                self.on_online(message)
                            continue

                        if isinstance(message, DeleteMessage):
                            if self.on_delete:
                                self.on_delete(message)
                            continue

                        if isinstance(message, SocketAck):
                            if self.on_ack:
                                self.on_ack(message)
                        else:
                            if self.on_message:
                                self.on_message(message)

                    except EOFError:
                        break

            except ConnectionAbortedError:
                break
            except ConnectionResetError:
                print("\n[x] Server đã ngắt kết nối.")
                break
            except Exception:
                if self.is_running:
                    traceback.print_exc()
                break

    def set_callback(self, callback):
        self.on_message = callback

    def set_ack_callback(self, callback):
        self.on_ack = callback

    def set_read_callback(self, callback):
        self.on_read = callback

    def set_online_callback(self, callback):
        print("SocketClient callback registered")
        self.on_online = callback

    def set_delete_callback(self, callback):
        self.on_delete = callback
