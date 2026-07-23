from fastapi import APIRouter
from pydantic import BaseModel

from controller import prescription_controller

router = APIRouter(prefix="/prescription", tags=["Prescription"])


class Prescription(BaseModel):
    diagnosis_details: str
    appointment_id: int


@router.post("")
def create_prescription(prescription: Prescription):
    return prescription_controller.create_prescription(prescription)


@router.get("")
def get_prescriptions():
    return prescription_controller.get_prescriptions()


@router.get("/{id}")
def get_prescription(id: int):
    return prescription_controller.get_prescription(id)


@router.put("/{id}")
def update_prescription(id: int, prescription: Prescription):
    return prescription_controller.update_prescription(id, prescription)


@router.delete("/{id}")
def delete_prescription(id: int):
    return prescription_controller.delete_prescription(id)
