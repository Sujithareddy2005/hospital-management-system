from fastapi import APIRouter
from pydantic import BaseModel

from controller import patient_controller

router = APIRouter(prefix="/patient", tags=["Patient"])


class Patient(BaseModel):
    patient_name: str
    age: int
    gender: str
    phone_number: str
    address: str


@router.post("")
def create_patient(patient: Patient):
    return patient_controller.create_patient(patient)


@router.get("")
def get_patients():
    return patient_controller.get_patients()


@router.get("/{id}")
def get_patient(id: int):
    return patient_controller.get_patient(id)


@router.put("/{id}")
def update_patient(id: int, patient: Patient):
    return patient_controller.update_patient(id, patient)


@router.delete("/{id}")
def delete_patient(id: int):
    return patient_controller.delete_patient(id)
