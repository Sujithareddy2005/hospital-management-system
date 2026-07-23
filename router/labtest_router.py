from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel

from controller import labtest_controller

router = APIRouter(prefix="/labtest", tags=["Labtest"])


class Labtest(BaseModel):
    test_name: str
    test_result: str
    test_cost: float
    test_date: date


@router.post("")
def create_labtest(labtest: Labtest):
    return labtest_controller.create_labtest(labtest)


@router.get("")
def get_labtests():
    return labtest_controller.get_labtests()


@router.get("/{id}")
def get_labtest(id: int):
    return labtest_controller.get_labtest(id)


@router.put("/{id}")
def update_labtest(id: int, labtest: Labtest):
    return labtest_controller.update_labtest(id, labtest)


@router.delete("/{id}")
def delete_labtest(id: int):
    return labtest_controller.delete_labtest(id)
