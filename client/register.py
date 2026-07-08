import bcrypt
import logging
from database.db import get_connection


def register_user(username, password):
    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users(username, password_hash) VALUES (?, ?)",
                (username, hashed_password.decode())
            )
            conn.commit()
            return True
    except Exception as e:
        logging.error(f"Lỗi đăng ký người dùng {username}: {e}")
        return False
