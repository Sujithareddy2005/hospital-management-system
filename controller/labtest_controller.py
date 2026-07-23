from repository import labtest_repository


def create_labtest(labtest):
    labtest_repository.create(
        labtest.test_name,
        labtest.test_result,
        labtest.test_cost,
        labtest.test_date,
    )
    return {"message": "Labtest Added Successfully"}


def get_labtests():
    return labtest_repository.find_all()


def get_labtest(labtest_id):
    item = labtest_repository.find_by_id(labtest_id)
    if item:
        return item
    return {"message": "Labtest not found"}


def update_labtest(labtest_id, labtest):
    item = labtest_repository.find_by_id(labtest_id)
    if not item:
        return {"message": "Labtest not found"}

    labtest_repository.update(
        labtest_id,
        labtest.test_name,
        labtest.test_result,
        labtest.test_cost,
        labtest.test_date,
    )
    return {"message": "Labtest updated successfully"}


def delete_labtest(labtest_id):
    item = labtest_repository.find_by_id(labtest_id)
    if not item:
        return {"message": "Labtest not found"}

    labtest_repository.delete(labtest_id)
    return {"message": "Labtest deleted successfully"}
