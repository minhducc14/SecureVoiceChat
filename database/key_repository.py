from database.db import get_connection


def get_public_key(username):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """
        SELECT public_key
        FROM users
        WHERE username=?
        """,

        (username,)
    )

    row = cursor.fetchone()

    conn.close()

    if row:

        return row[0]

    return None
