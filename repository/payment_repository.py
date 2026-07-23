from config.db_connection import get_cursor


def create(amount_paid, payment_method, payment_date):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO payment(amount_paid, payment_method, payment_date) VALUES (%s, %s, %s)",
            (amount_paid, payment_method, payment_date),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM payment")
        return cursor.fetchall()


def find_by_id(payment_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM payment WHERE id=%s", (payment_id,))
        return cursor.fetchone()


def update(payment_id, amount_paid, payment_method, payment_date):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE payment SET amount_paid=%s, payment_method=%s, payment_date=%s WHERE id=%s",
            (amount_paid, payment_method, payment_date, payment_id),
        )


def delete(payment_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM payment WHERE id=%s", (payment_id,))
