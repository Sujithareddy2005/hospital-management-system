from config.db_connection import get_cursor


def create(doctor_name, specialization, phone_number, experience):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO doctor(doctor_name, specialization, phone_number, experience) VALUES (%s, %s, %s, %s)",
            (doctor_name, specialization, phone_number, experience),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM doctor")
        return cursor.fetchall()


def find_by_id(doctor_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM doctor WHERE id=%s", (doctor_id,))
        return cursor.fetchone()


def update(doctor_id, doctor_name, specialization, phone_number, experience):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE doctor SET doctor_name=%s, specialization=%s, phone_number=%s, experience=%s WHERE id=%s",
            (doctor_name, specialization, phone_number, experience, doctor_id),
        )


def delete(doctor_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM doctor WHERE id=%s", (doctor_id,))


def has_appointments(doctor_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM appointment WHERE doctor_id=%s", (doctor_id,))
        return cursor.fetchone() is not None
