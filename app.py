from fastapi import FastAPI

from router import (
    appointment_router,
    doctor_router,
    labtest_router,
    medicine_router,
    patient_router,
    payment_router,
    prescription_medicine_router,
    prescription_router,
)

app = FastAPI(title="Hospital Management API")

app.include_router(doctor_router.router)
app.include_router(patient_router.router)
app.include_router(medicine_router.router)
app.include_router(appointment_router.router)
app.include_router(prescription_router.router)
app.include_router(prescription_medicine_router.router)
app.include_router(labtest_router.router)
app.include_router(payment_router.router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
