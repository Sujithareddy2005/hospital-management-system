from config.db_connection import get_cursor


def create(patient_name, age, gender, phone_number, address):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO patient(patient_name, age, gender, phone_number, address) VALUES (%s, %s, %s, %s, %s)",
            (patient_name, age, gender, phone_number, address),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM patient")
        return cursor.fetchall()


def find_by_id(patient_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM patient WHERE id=%s", (patient_id,))
        return cursor.fetchone()


def update(patient_id, patient_name, age, gender, phone_number, address):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE patient SET patient_name=%s, age=%s, gender=%s, phone_number=%s, address=%s WHERE id=%s",
            (patient_name, age, gender, phone_number, address, patient_id),
        )


def delete(patient_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM patient WHERE id=%s", (patient_id,))


def has_appointments(patient_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM appointment WHERE patient_id=%s", (patient_id,))
        return cursor.fetchone() is not None
