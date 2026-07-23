from config.db_connection import get_cursor


def create(doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO appointment(doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM appointment")
        return cursor.fetchall()


def find_by_id(appointment_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM appointment WHERE id=%s", (appointment_id,))
        return cursor.fetchone()


def find_doctor_conflict(doctor_id, appointment_date, start_time, exclude_id=None):
    with get_cursor() as cursor:
        if exclude_id is None:
            cursor.execute(
                "SELECT * FROM appointment WHERE doctor_id=%s AND appointment_date=%s AND start_time=%s",
                (doctor_id, appointment_date, start_time),
            )
        else:
            cursor.execute(
                "SELECT * FROM appointment WHERE doctor_id=%s AND appointment_date=%s AND start_time=%s AND id != %s",
                (doctor_id, appointment_date, start_time, exclude_id),
            )
        return cursor.fetchone()


def find_patient_conflict(patient_id, appointment_date, exclude_id=None):
    with get_cursor() as cursor:
        if exclude_id is None:
            cursor.execute(
                "SELECT * FROM appointment WHERE patient_id=%s AND appointment_date=%s",
                (patient_id, appointment_date),
            )
        else:
            cursor.execute(
                "SELECT * FROM appointment WHERE patient_id=%s AND appointment_date=%s AND id != %s",
                (patient_id, appointment_date, exclude_id),
            )
        return cursor.fetchone()


def update(appointment_id, doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE appointment SET doctor_id=%s, patient_id=%s, appointment_date=%s, start_time=%s, end_time=%s, visit_reason=%s, token_number=%s WHERE id=%s",
            (doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number, appointment_id),
        )


def delete(appointment_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM appointment WHERE id=%s", (appointment_id,))
