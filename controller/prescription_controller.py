from repository import appointment_repository, prescription_repository


def create_prescription(prescription):
    appointment = appointment_repository.find_by_id(prescription.appointment_id)
    if not appointment:
        return {"message": "Appointment not found"}

    existing = prescription_repository.find_by_appointment_id(prescription.appointment_id)
    if existing:
        return {"message": "Prescription already exists for this appointment"}

    prescription_repository.create(
        prescription.diagnosis_details,
        prescription.appointment_id,
    )
    return {"message": "Prescription Created Successfully"}


def get_prescriptions():
    return prescription_repository.find_all()


def get_prescription(prescription_id):
    item = prescription_repository.find_by_id(prescription_id)
    if item:
        return item
    return {"message": "Prescription not found"}


def update_prescription(prescription_id, prescription):
    item = prescription_repository.find_by_id(prescription_id)
    if not item:
        return {"message": "Prescription not found"}

    appointment = appointment_repository.find_by_id(prescription.appointment_id)
    if not appointment:
        return {"message": "Appointment not found"}

    existing = prescription_repository.find_by_appointment_id(
        prescription.appointment_id,
        exclude_id=prescription_id,
    )
    if existing:
        return {"message": "Prescription already exists for this appointment"}

    prescription_repository.update(
        prescription_id,
        prescription.diagnosis_details,
        prescription.appointment_id,
    )
    return {"message": "Prescription updated successfully"}


def delete_prescription(prescription_id):
    item = prescription_repository.find_by_id(prescription_id)
    if not item:
        return {"message": "Prescription not found"}

    prescription_repository.delete(prescription_id)
    return {"message": "Prescription deleted successfully"}
