from repository import medicine_repository


def create_medicine(medicine):
    medicine_repository.create(medicine.medicine_name, medicine.price)
    return {"message": "Medicine Added Successfully"}


def get_medicines():
    return medicine_repository.find_all()


def get_medicine(medicine_id):
    item = medicine_repository.find_by_id(medicine_id)
    if item:
        return item
    return {"message": "Medicine not found"}


def update_medicine(medicine_id, medicine):
    item = medicine_repository.find_by_id(medicine_id)
    if not item:
        return {"message": "Medicine not found"}

    medicine_repository.update(medicine_id, medicine.medicine_name, medicine.price)
    return {"message": "Medicine updated successfully"}


def delete_medicine(medicine_id):
    item = medicine_repository.find_by_id(medicine_id)
    if not item:
        return {"message": "Medicine not found"}

    medicine_repository.delete(medicine_id)
    return {"message": "Medicine deleted successfully"}
