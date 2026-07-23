from config.db_connection import get_cursor


def create(diagnosis_details, appointment_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO prescription(diagnosis_details, appointment_id) VALUES (%s, %s)",
            (diagnosis_details, appointment_id),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM prescription")
        return cursor.fetchall()


def find_by_id(prescription_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM prescription WHERE id=%s", (prescription_id,))
        return cursor.fetchone()


def find_by_appointment_id(appointment_id, exclude_id=None):
    with get_cursor() as cursor:
        if exclude_id is None:
            cursor.execute(
                "SELECT * FROM prescription WHERE appointment_id=%s",
                (appointment_id,),
            )
        else:
            cursor.execute(
                "SELECT * FROM prescription WHERE appointment_id=%s AND id != %s",
                (appointment_id, exclude_id),
            )
        return cursor.fetchone()


def update(prescription_id, diagnosis_details, appointment_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE prescription SET diagnosis_details=%s, appointment_id=%s WHERE id=%s",
            (diagnosis_details, appointment_id, prescription_id),
        )


def delete(prescription_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM prescription WHERE id=%s", (prescription_id,))
