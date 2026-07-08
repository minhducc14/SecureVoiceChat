import bcrypt
from crypto.rsa_crypto import generate_key_pair
from database.db import get_connection


def register_user(username, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        password_hash = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()

        private_key_path, public_key_path = generate_key_pair(
            username
        )

        cursor.execute(
            """
            INSERT INTO users(
                username,
                password_hash,
                public_key
            )
            VALUES(?,?,?)
            """,
            (
                username,
                password_hash,
                public_key_path
            )
        )

        conn.commit()

        return True

    except Exception as e:

        print(e)

        return False

    finally:

        conn.close()


def login_user(username, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, username, password_hash, public_key
        FROM users
        WHERE username = ?
        """,
        (username,)
    )

    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    if bcrypt.checkpw(password.encode(), row[2].encode()):

        return {
            "id": row[0],
            "username": row[1],
            "public_key": row[3]
        }

    return None


def get_all_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username
        FROM users
        ORDER BY username
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def delete_user(username):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM users
        WHERE username=?
        """,
        (username,)
    )

    conn.commit()
    conn.close()


def get_username(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT username
        FROM users
        WHERE id=?
        """,

        (user_id,)

    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return row[0]
    return "Unknown"
