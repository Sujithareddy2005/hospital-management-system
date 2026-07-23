from repository import prescription_medicine_repository


def create_prescription_medicine(prescription_medicine):
    prescription_medicine_repository.create(
        prescription_medicine.prescription_id,
        prescription_medicine.medicine_id,
    )
    return {"message": "Prescription_Medicine Added Successfully"}


def get_prescription_medicines():
    return prescription_medicine_repository.find_all()


def get_prescription_medicine(prescription_id, medicine_id):
    item = prescription_medicine_repository.find_by_ids(prescription_id, medicine_id)
    if item:
        return item
    return {"message": "Prescription_Medicine not found"}


def update_prescription_medicine(prescription_id, medicine_id, prescription_medicine):
    item = prescription_medicine_repository.find_by_ids(prescription_id, medicine_id)
    if not item:
        return {"message": "Prescription_Medicine not found"}

    prescription_medicine_repository.update(
        prescription_id,
        medicine_id,
        prescription_medicine.prescription_id,
        prescription_medicine.medicine_id,
    )
    return {"message": "Prescription_Medicine updated successfully"}


def delete_prescription_medicine(prescription_id, medicine_id):
    item = prescription_medicine_repository.find_by_ids(prescription_id, medicine_id)
    if not item:
        return {"message": "Prescription_Medicine not found"}

    prescription_medicine_repository.delete(prescription_id, medicine_id)
    return {"message": "Prescription_Medicine deleted successfully"}
