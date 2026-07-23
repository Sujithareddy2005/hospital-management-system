from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel

from controller import payment_controller

router = APIRouter(prefix="/payment", tags=["Payment"])


class Payment(BaseModel):
    amount_paid: float
    payment_method: str
    payment_date: date


@router.post("")
def create_payment(payment: Payment):
    return payment_controller.create_payment(payment)


@router.get("")
def get_payments():
    return payment_controller.get_payments()


@router.get("/{id}")
def get_payment(id: int):
    return payment_controller.get_payment(id)


@router.put("/{id}")
def update_payment(id: int, payment: Payment):
    return payment_controller.update_payment(id, payment)


@router.delete("/{id}")
def delete_payment(id: int):
    return payment_controller.delete_payment(id)
