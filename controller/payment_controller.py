from repository import payment_repository


def create_payment(payment):
    payment_repository.create(
        payment.amount_paid,
        payment.payment_method,
        payment.payment_date,
    )
    return {"message": "Payment Added Successfully"}


def get_payments():
    return payment_repository.find_all()


def get_payment(payment_id):
    item = payment_repository.find_by_id(payment_id)
    if item:
        return item
    return {"message": "payment not found"}


def update_payment(payment_id, payment):
    item = payment_repository.find_by_id(payment_id)
    if not item:
        return {"message": "Payment not found"}

    payment_repository.update(
        payment_id,
        payment.amount_paid,
        payment.payment_method,
        payment.payment_date,
    )
    return {"message": "Payment updated successfully"}


def delete_payment(payment_id):
    item = payment_repository.find_by_id(payment_id)
    if not item:
        return {"message": "Payment not found"}

    payment_repository.delete(payment_id)
    return {"message": "Payment deleted successfully"}
