from config.db_connection import get_cursor


def create(medicine_name, price):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO medicine(medicine_name, price) VALUES (%s, %s)",
            (medicine_name, price),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM medicine")
        return cursor.fetchall()


def find_by_id(medicine_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM medicine WHERE id=%s", (medicine_id,))
        return cursor.fetchone()


def update(medicine_id, medicine_name, price):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE medicine SET medicine_name=%s, price=%s WHERE id=%s",
            (medicine_name, price, medicine_id),
        )


def delete(medicine_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM medicine WHERE id=%s", (medicine_id,))
