from repository import patient_repository


def create_patient(patient):
    patient_repository.create(
        patient.patient_name,
        patient.age,
        patient.gender,
        patient.phone_number,
        patient.address,
    )
    return {"message": "Patient Added Successfully"}


def get_patients():
    return patient_repository.find_all()


def get_patient(patient_id):
    item = patient_repository.find_by_id(patient_id)
    if item:
        return item
    return {"message": "Patient not found"}


def update_patient(patient_id, patient):
    item = patient_repository.find_by_id(patient_id)
    if not item:
        return {"message": "Patient not found"}

    patient_repository.update(
        patient_id,
        patient.patient_name,
        patient.age,
        patient.gender,
        patient.phone_number,
        patient.address,
    )
    return {"message": "Patient updated successfully"}


def delete_patient(patient_id):
    item = patient_repository.find_by_id(patient_id)
    if not item:
        return {"message": "Patient not found"}

    if patient_repository.has_appointments(patient_id):
        return {"message": "Patient has appointments. Cannot delete."}

    patient_repository.delete(patient_id)
    return {"message": "Patient deleted successfully"}
