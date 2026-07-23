from repository import doctor_repository


def create_doctor(doctor):
    doctor_repository.create(
        doctor.doctor_name,
        doctor.specialization,
        doctor.phone_number,
        doctor.experience,
    )
    return {"message": "Doctor Added Successfully"}


def get_doctors():
    return doctor_repository.find_all()


def get_doctor(doctor_id):
    item = doctor_repository.find_by_id(doctor_id)
    if item:
        return item
    return {"message": "Doctor not found"}


def update_doctor(doctor_id, doctor):
    item = doctor_repository.find_by_id(doctor_id)
    if not item:
        return {"message": "Doctor not found"}

    doctor_repository.update(
        doctor_id,
        doctor.doctor_name,
        doctor.specialization,
        doctor.phone_number,
        doctor.experience,
    )
    return {"message": "Doctor updated successfully"}


def delete_doctor(doctor_id):
    item = doctor_repository.find_by_id(doctor_id)
    if not item:
        return {"message": "Doctor not found"}

    if doctor_repository.has_appointments(doctor_id):
        return {"message": "Doctor has appointments. Cannot delete."}

    doctor_repository.delete(doctor_id)
    return {"message": "Doctor deleted successfully"}
