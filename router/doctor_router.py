from fastapi import APIRouter
from pydantic import BaseModel

from controller import doctor_controller

router = APIRouter(prefix="/doctor", tags=["Doctor"])


class Doctor(BaseModel):
    doctor_name: str
    specialization: str
    phone_number: str
    experience: int


@router.post("")
def create_doctor(doctor: Doctor):
    return doctor_controller.create_doctor(doctor)


@router.get("")
def get_doctors():
    return doctor_controller.get_doctors()


@router.get("/{id}")
def get_doctor(id: int):
    return doctor_controller.get_doctor(id)


@router.put("/{id}")
def update_doctor(id: int, doctor: Doctor):
    return doctor_controller.update_doctor(id, doctor)


@router.delete("/{id}")
def delete_doctor(id: int):
    return doctor_controller.delete_doctor(id)
