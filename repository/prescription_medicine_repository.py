from config.db_connection import get_cursor


def create(prescription_id, medicine_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO prescription_medicine(prescription_id, medicine_id) VALUES (%s, %s)",
            (prescription_id, medicine_id),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM prescription_medicine")
        return cursor.fetchall()


def find_by_ids(prescription_id, medicine_id):
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM prescription_medicine WHERE prescription_id=%s AND medicine_id=%s",
            (prescription_id, medicine_id),
        )
        return cursor.fetchone()


def update(old_prescription_id, old_medicine_id, prescription_id, medicine_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE prescription_medicine SET prescription_id=%s, medicine_id=%s WHERE prescription_id=%s AND medicine_id=%s",
            (prescription_id, medicine_id, old_prescription_id, old_medicine_id),
        )


def delete(prescription_id, medicine_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "DELETE FROM prescription_medicine WHERE prescription_id=%s AND medicine_id=%s",
            (prescription_id, medicine_id),
        )
