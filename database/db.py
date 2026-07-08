import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "secure_chat.db"
)


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Users
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        public_key TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Voice Messages
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS voice_messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        sender_id INTEGER,

        receiver_id INTEGER,

        filename TEXT,

        encrypted_key BLOB,

        nonce BLOB,

        encrypted_file BLOB,

        signature BLOB,

        timestamp TEXT,

        status TEXT,

        deleted INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

    print("Database initialized successfully")
