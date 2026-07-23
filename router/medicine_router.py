from fastapi import APIRouter
from pydantic import BaseModel

from controller import medicine_controller

router = APIRouter(prefix="/medicine", tags=["Medicine"])


class Medicine(BaseModel):
    medicine_name: str
    price: float


@router.post("")
def create_medicine(medicine: Medicine):
    return medicine_controller.create_medicine(medicine)


@router.get("")
def get_medicines():
    return medicine_controller.get_medicines()


@router.get("/{id}")
def get_medicine(id: int):
    return medicine_controller.get_medicine(id)


@router.put("/{id}")
def update_medicine(id: int, medicine: Medicine):
    return medicine_controller.update_medicine(id, medicine)


@router.delete("/{id}")
def delete_medicine(id: int):
    return medicine_controller.delete_medicine(id)
