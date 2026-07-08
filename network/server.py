import os
import sys
import time
import socket
import pickle
import threading

# Import các Models
from models.voice_message import VoiceMessage
from models.socket_ack import SocketAck
from models.read_ack import ReadAck
from models.online_status import OnlineStatus
from models.delete_message import DeleteMessage

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

HOST = "127.0.0.1"
PORT = 5000

# Lưu trữ danh sách client: { "user_id_string": socket_object }
clients = {}


def broadcast_online_status(user_id, online):

    print(f"[SERVER] Broadcast: user={user_id}, online={online}")
    print(f"[SERVER] Clients = {list(clients.keys())}")

    status = OnlineStatus(
        user_id=int(user_id),
        online=online
    )

    data = pickle.dumps(status)

    for uid, sock in list(clients.items()):

        if uid == str(user_id):
            continue

        try:
            print(f"[SERVER] --> Send to {uid}")
            sock.sendall(data)

        except Exception as e:
            print(e)


def handle_client(client_socket, address):
    print(f"\n[+] Client connected: {address}")

    try:
        # Bước 1: Nhận user_id từ Client khi vừa kết nối
        username = client_socket.recv(1024).decode().strip()
        clients[username] = client_socket
        print(f"[-] Đăng nhập thành công với User ID: {username}")

        # Bước 2: Báo cho Client này biết những ai ĐANG ONLINE
        print(f"[-] Đang đồng bộ danh sách Online cho User {username}...")
        for uid in list(clients.keys()):
            if uid == username:
                continue

            status = OnlineStatus(user_id=int(uid), online=True)
            client_socket.sendall(pickle.dumps(status))

            # CHỐNG DÍNH GÓI TIN (TCP Sticky Packets)
            time.sleep(0.05)

            print(
                f"    -> Đã gửi trạng thái Online của User {uid} cho User {username}")

        # Bước 3: Phát loa thông báo cho MỌI NGƯỜI biết Client này VỪA ONLINE
        print(f"[-] Phát broadcast User {username} vừa ONLINE...")
        time.sleep(0.05)
        broadcast_online_status(username, True)

        # Bước 4: Vòng lặp nhận tin nhắn
        while True:
            data = client_socket.recv(5 * 1024 * 1024)
            if not data:
                break

            try:
                message = pickle.loads(data)
                receiver = str(message.receiver_id)

                # ===== DeleteMessage =====
                if isinstance(message, DeleteMessage):

                    if receiver in clients:

                        clients[receiver].sendall(
                            pickle.dumps(message)
                        )

                        print(
                            f"[Delete] {message.message_id} -> {receiver}"
                        )

                    continue
                # ===== Xử lý ReadAck =====
                if isinstance(message, ReadAck):
                    if receiver in clients:
                        clients[receiver].sendall(pickle.dumps(message))
                        print(
                            f"[ReadAck] Đã chuyển tiếp từ {message.sender_id} -> {receiver}")
                    else:
                        print(f"[ReadAck] User {receiver} đang offline.")
                    continue

                # ===== Xử lý VoiceMessage =====
                if receiver in clients:
                    clients[receiver].sendall(pickle.dumps(message))
                    print(f"[VoiceMessage] Đã chuyển tiếp đến User {receiver}")
                else:
                    print(
                        f"[VoiceMessage] User {receiver} đang offline, tin nhắn sẽ được xử lý qua DB.")

                print("=" * 40)
                print("📩 Voice Message Received")
                print(f"   Sender ID   : {message.sender_id}")
                print(f"   Receiver ID : {message.receiver_id}")
                print(f"   Filename    : {message.filename}")
                print(f"   Timestamp   : {message.timestamp}")
                print("=" * 40)

                # Phản hồi lại Ack cho người gửi
                ack = SocketAck(filename=message.filename,
                                receiver_id=message.receiver_id)
                client_socket.sendall(pickle.dumps(ack))

            except Exception as e:
                print(f"[Receive Parse Error]: {e}")

    except Exception as e:
        print(f"[Connection Error] {address}: {e}")

    finally:
        # Bước 5: Xử lý ngắt kết nối
        print(f"\n[x] Client disconnected: {address}")
        if 'username' in locals() and username in clients:
            del clients[username]
            broadcast_online_status(username, False)

        client_socket.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Khắc phục lỗi "Address already in use" khi tắt mở server liên tục
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print("=" * 40)
    print("🚀 Secure Voice Chat Server")
    print(f"🎧 Listening on {HOST}:{PORT}")
    print("=" * 40)

    while True:
        client_socket, address = server.accept()
        thread = threading.Thread(target=handle_client, args=(
            client_socket, address), daemon=True)
        thread.start()


if __name__ == "__main__":
    start_server()
