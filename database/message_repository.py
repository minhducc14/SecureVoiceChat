from database.db import get_connection


def save_message(message):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO voice_messages(
                sender_id,
                receiver_id,
                filename,
                encrypted_key,
                nonce,
                encrypted_file,
                signature,
                timestamp,
                status
            )
            VALUES(?,?,?,?,?,?,?,?,?)
            """,
            (
                message.sender_id,
                message.receiver_id,
                message.filename,
                message.encrypted_key,
                message.nonce,
                message.encrypted_file,
                message.signature,
                message.timestamp,
                message.status
            )
        )
        conn.commit()
    except Exception as e:
        print(f"❌ Lỗi khi lưu tin nhắn vào DB: {e}")
        if conn:
            conn.rollback()
    finally:
        conn.close()


def load_messages(user1, user2):
    conn = get_connection()
    rows = []
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT
                id,
                sender_id,
                receiver_id,
                filename,
                encrypted_key,
                nonce,
                encrypted_file,
                signature,
                timestamp,
                status,
                deleted
            FROM voice_messages
            WHERE
            (sender_id=? AND receiver_id=?)
            OR
            (sender_id=? AND receiver_id=?)
            ORDER BY id
            """,
            (user1, user2, user2, user1)
        )
        rows = cursor.fetchall()
    except Exception as e:
        print(f"❌ Lỗi khi tải tin nhắn từ DB: {e}")
    finally:
        conn.close()
    return rows


def update_status(filename, sender_id, status):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE voice_messages
            SET status=?
            WHERE filename=?
            AND sender_id=?
            """,
            (status, filename, sender_id)
        )
        conn.commit()
    except Exception as e:
        print(f"❌ Lỗi update_status: {e}")
    finally:
        conn.close()


def update_read_status(sender_id, receiver_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE voice_messages
            SET status='read'
            WHERE sender_id=?
            AND receiver_id=?
            AND status='delivered'
            """,
            (sender_id, receiver_id)
        )
        conn.commit()
    except Exception as e:
        print(f"❌ Lỗi update_read_status: {e}")
    finally:
        conn.close()


def delete_message(message_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE voice_messages
            SET deleted = 1
            WHERE id = ?
            """,
            (message_id,)
        )
        conn.commit()
    except Exception as e:
        print(f"❌ Lỗi delete_message: {e}")
    finally:
        conn.close()


def restore_message(message_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE voice_messages
            SET deleted = 0
            WHERE id = ?
            """,
            (message_id,)
        )
        conn.commit()
    except Exception as e:
        print(f"❌ Lỗi restore_message: {e}")
    finally:
        conn.close()
