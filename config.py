import os

BASE_DIR = os.path.dirname(__file__)

DATABASE = os.path.join(
    BASE_DIR,
    "database",
    "secure_chat.db"
)

KEY_DIR = os.path.join(
    BASE_DIR,
    "keys",
    "users"
)

AUDIO_SENT = os.path.join(
    BASE_DIR,
    "audio",
    "sent"
)

AUDIO_RECEIVED = os.path.join(
    BASE_DIR,
    "audio",
    "received"
)

HOST = "127.0.0.1"

PORT = 9999

AES_KEY_SIZE = 32

RSA_KEY_SIZE = 2048
