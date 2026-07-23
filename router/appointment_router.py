from datetime import date, time

from fastapi import APIRouter
from pydantic import BaseModel

from controller import appointment_controller

router = APIRouter(prefix="/appointment", tags=["Appointment"])


class Appointment(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: date
    start_time: time
    end_time: time
    visit_reason: str
    token_number: int


@router.post("")
def create_appointment(appointment: Appointment):
    return appointment_controller.create_appointment(appointment)


@router.get("")
def get_appointments():
    return appointment_controller.get_appointments()


@router.get("/{id}")
def get_appointment(id: int):
    return appointment_controller.get_appointment(id)


@router.put("/{id}")
def update_appointment(id: int, appointment: Appointment):
    return appointment_controller.update_appointment(id, appointment)


@router.delete("/{id}")
def delete_appointment(id: int):
    return appointment_controller.delete_appointment(id)
