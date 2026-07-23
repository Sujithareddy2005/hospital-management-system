from fastapi import APIRouter
from pydantic import BaseModel

from controller import prescription_medicine_controller

router = APIRouter(prefix="/prescription_medicine", tags=["Prescription Medicine"])


class PrescriptionMedicine(BaseModel):
    prescription_id: int
    medicine_id: int


@router.post("")
def create_prescription_medicine(prescription_medicine: PrescriptionMedicine):
    return prescription_medicine_controller.create_prescription_medicine(prescription_medicine)


@router.get("")
def get_prescription_medicines():
    return prescription_medicine_controller.get_prescription_medicines()


@router.get("/{prescription_id}/{medicine_id}")
def get_prescription_medicine(prescription_id: int, medicine_id: int):
    return prescription_medicine_controller.get_prescription_medicine(prescription_id, medicine_id)


@router.put("/{prescription_id}/{medicine_id}")
def update_prescription_medicine(
    prescription_id: int,
    medicine_id: int,
    prescription_medicine: PrescriptionMedicine,
):
    return prescription_medicine_controller.update_prescription_medicine(
        prescription_id,
        medicine_id,
        prescription_medicine,
    )


@router.delete("/{prescription_id}/{medicine_id}")
def delete_prescription_medicine(prescription_id: int, medicine_id: int):
    return prescription_medicine_controller.delete_prescription_medicine(
        prescription_id,
        medicine_id,
    )
