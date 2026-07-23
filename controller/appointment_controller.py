from datetime import date, datetime

from repository import appointment_repository, doctor_repository, patient_repository


def _validate_duration(start_time, end_time):
    start = datetime.combine(date.today(), start_time)
    end = datetime.combine(date.today(), end_time)

    if end <= start:
        return {"message": "End time must be greater than start time"}

    duration = end - start
    if duration.total_seconds() != 3600:
        return {"message": "Appointment duration must be exactly 1 hour"}

    return None


def create_appointment(appointment):
    doctor = doctor_repository.find_by_id(appointment.doctor_id)
    if not doctor:
        return {"message": "Doctor not found"}

    patient = patient_repository.find_by_id(appointment.patient_id)
    if not patient:
        return {"message": "Patient not found"}

    if appointment_repository.find_doctor_conflict(
        appointment.doctor_id, appointment.appointment_date, appointment.start_time
    ):
        return {"message": "Doctor already has an appointment at this time"}

    if appointment_repository.find_patient_conflict(
        appointment.patient_id, appointment.appointment_date
    ):
        return {"message": "Patient already has an appointment on this date"}

    duration_error = _validate_duration(appointment.start_time, appointment.end_time)
    if duration_error:
        return duration_error

    appointment_repository.create(
        appointment.doctor_id,
        appointment.patient_id,
        appointment.appointment_date,
        appointment.start_time,
        appointment.end_time,
        appointment.visit_reason,
        appointment.token_number,
    )
    return {"message": "Appointment Added Successfully"}


def get_appointments():
    return appointment_repository.find_all()


def get_appointment(appointment_id):
    item = appointment_repository.find_by_id(appointment_id)
    if item:
        return item
    return {"message": "Appointment not found"}


def update_appointment(appointment_id, appointment):
    item = appointment_repository.find_by_id(appointment_id)
    if not item:
        return {"message": "Appointment not found"}

    doctor = doctor_repository.find_by_id(appointment.doctor_id)
    if not doctor:
        return {"message": "Doctor not found"}

    patient = patient_repository.find_by_id(appointment.patient_id)
    if not patient:
        return {"message": "Patient not found"}

    if appointment_repository.find_doctor_conflict(
        appointment.doctor_id,
        appointment.appointment_date,
        appointment.start_time,
        exclude_id=appointment_id,
    ):
        return {"message": "Doctor already has an appointment at this time"}

    if appointment_repository.find_patient_conflict(
        appointment.patient_id,
        appointment.appointment_date,
        exclude_id=appointment_id,
    ):
        return {"message": "Patient already has an appointment on this date"}

    duration_error = _validate_duration(appointment.start_time, appointment.end_time)
    if duration_error:
        return duration_error

    appointment_repository.update(
        appointment_id,
        appointment.doctor_id,
        appointment.patient_id,
        appointment.appointment_date,
        appointment.start_time,
        appointment.end_time,
        appointment.visit_reason,
        appointment.token_number,
    )
    return {"message": "Appointment updated successfully"}


def delete_appointment(appointment_id):
    item = appointment_repository.find_by_id(appointment_id)
    if not item:
        return {"message": "Appointment not found"}

    appointment_repository.delete(appointment_id)
    return {"message": "Appointment deleted successfully"}
