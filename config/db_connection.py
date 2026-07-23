import os
from contextlib import contextmanager

import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "sujitha"),
        password=os.getenv("DB_PASSWORD", "sujitha10"),
        database=os.getenv("DB_NAME", "hospital_db"),
    )


@contextmanager
def get_cursor(dictionary=True, commit=False):
    conn = get_connection()
    cursor = conn.cursor(dictionary=dictionary)
    try:
        yield cursor
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()
