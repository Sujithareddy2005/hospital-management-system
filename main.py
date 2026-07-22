from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, date, time
import mysql.connector

app = FastAPI()

conn = mysql.connector.connect(
    host = "localhost",
    user = "sujitha",
    password = "sujitha10",
    database = "hospital_db"
)

cursor = conn.cursor(dictionary = True)


# ------------------- Doctor API -------------------

class Doctor(BaseModel):
    doctor_name: str
    specialization: str
    phone_number: str
    experience: int

@app.post("/doctor")
def create_doctor(doctor: Doctor):
    query = "Insert into doctor(doctor_name, specialization, phone_number, experience) values (%s, %s, %s, %s)"
    values = (doctor.doctor_name, doctor.specialization, doctor.phone_number, doctor.experience)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Doctor Added Successfully"
}

@app.get("/doctor")
def get_doctor():
    items = []
    cursor.execute("select * from doctor")
    items = cursor.fetchall()
    return items

@app.get("/doctor/{id}")
def get_single_doctor(id: int):
    cursor.execute("select * from doctor where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Doctor not found"
        }
    
@app.put("/doctor/{id}")
def update_doctor(id: int, doctor: Doctor):
    cursor.execute("select * from doctor where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Doctor not found"
        }
    query = "update doctor set doctor_name=%s, specialization=%s, phone_number=%s, experience=%s where id=%s"
    values = (doctor.doctor_name, doctor.specialization, doctor.phone_number, doctor.experience, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Doctor updated successfully"
    }

@app.delete("/doctor/{id}")
def delete_doctor(id: int):
    cursor.execute("select * from doctor where id=%s", (id,))
    item = cursor.fetchone()

    if not item:
        return {
            "message": "Doctor not found"
        }
    
    cursor.execute("select * from appointment where doctor_id=%s", (id,))
    appointment = cursor.fetchone()
    
    if appointment:
        return {
            "message": "Doctor has appointments. Cannot delete."
        }

    cursor.execute("delete from doctor where id=%s", (id,))
    conn.commit()
    return {
        "message": "Doctor deleted successfully"
    }


# --------------------- Patient API ----------------------

class Patient(BaseModel):
    patient_name: str
    age: int
    gender: str
    phone_number: str
    address: str

@app.post("/patient")
def create_patient(patient: Patient):
    query = "insert into patient(patient_name, age, gender, phone_number, address) values (%s, %s, %s, %s, %s)"
    values = (patient.patient_name, patient.age, patient.gender, patient.phone_number, patient.address)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Patient Added Successfully"
}

@app.get("/patient")
def get_patient():
    items = []
    cursor.execute("select * from patient")
    items = cursor.fetchall()
    return items

@app.get("/patient/{id}")
def get_single_patient(id: int):
    cursor.execute("select * from patient where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Patient not found"
        }
    
@app.put("/patient/{id}")
def update_patient(id: int, patient: Patient):
    cursor.execute("select * from patient where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Patient not found"
        }
    query = "update patient set patient_name=%s, age=%s, gender=%s, phone_number=%s, address=%s where id=%s"
    values = (patient.patient_name, patient.age, patient.gender, patient.phone_number, patient.address, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Patient updated successfully"
    }

@app.delete("/patient/{id}")
def delete_patient(id: int):
    cursor.execute("select * from patient where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Patient not found"
        }
    
    cursor.execute("select * from appointment where patient_id=%s", (id,))

    appointment = cursor.fetchone()

    if appointment:
        return {
            "message": "Patient has appointments. Cannot delete."
        }
    
    cursor.execute("delete from patient where id=%s", (id,))
    conn.commit()
    return {
        "message": "Patient deleted successfully"
    }


# -------------------- Medicine API -------------------

class Medicine(BaseModel):
    medicine_name: str
    price: float

@app.post("/medicine")
def create_medicine(medicine: Medicine):
    query = "insert into medicine(medicine_name, price) values (%s, %s)"
    values = (medicine.medicine_name, medicine.price)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Medicine Added Successfully"
}

@app.get("/medicine")
def get_medicine():
    items = []
    cursor.execute("select * from medicine")
    items = cursor.fetchall()
    return items

@app.get("/medicine/{id}")
def get_single_medicine(id: int):
    cursor.execute("select * from medicine where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Medicine not found"
        }
    
@app.put("/medicine/{id}")
def update_medicine(id: int, medicine: Medicine):
    cursor.execute("select * from medicine where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Medicine not found"
        }
    query = "update medicine set medicine_name=%s, price=%s where id=%s"
    values = (medicine.medicine_name, medicine.price, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Medicine updated successfully"
    }

@app.delete("/medicine/{id}")
def delete_medicine(id: int):
    cursor.execute("select * from medicine where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Medicine not found"
        }
    cursor.execute("delete from medicine where id=%s", (id,))
    conn.commit()
    return {
        "message": "Medicine deleted successfully"
    }


# ------------------- Appointment API ------------------

class Appointment(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: date
    start_time: time
    end_time: time
    visit_reason: str
    token_number: int

@app.post("/appointment")
def create_appointment(appointment: Appointment):
    cursor.execute("SELECT * FROM doctor WHERE id=%s", (appointment.doctor_id,))
    doctor = cursor.fetchone()
    if not doctor:
        return {
            "message": "Doctor not found"
    }

    cursor.execute("SELECT * FROM patient WHERE id=%s", (appointment.patient_id,))
    patient = cursor.fetchone()
    if not patient:
        return {
            "message": "Patient not found"
    }
    cursor.execute("SELECT * FROM appointment WHERE doctor_id=%s AND appointment_date=%s AND start_time=%s", (appointment.doctor_id, appointment.appointment_date, appointment.start_time))

    item = cursor.fetchone()

    if item:
        return {
            "message": "Doctor already has an appointment at this time"
        }
    
    cursor.execute("SELECT * FROM appointment WHERE patient_id=%s AND appointment_date=%s", (appointment.patient_id, appointment.appointment_date))

    item = cursor.fetchone()

    if item:
        return {
        "message": "Patient already has an appointment on this date"
    }

    start = datetime.combine(date.today(), appointment.start_time)
    end = datetime.combine(date.today(), appointment.end_time)
    if end <= start:
        return {
            "message": "End time must be greater than start time"
        }
    
    duration = end - start
    if duration.total_seconds() != 3600:
        return {
            "message": "Appointment duration must be exactly 1 hour"
        }
    query = "INSERT INTO appointment(doctor_id, patient_id, appointment_date, start_time, end_time, visit_reason, token_number) VALUES (%s, %s, %s, %s, %s, %s, %s)"

    values = (appointment.doctor_id, appointment.patient_id, appointment.appointment_date, appointment.start_time, appointment.end_time, appointment.visit_reason, appointment.token_number)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Appointment Added Successfully"
    }

@app.get("/appointment")
def get_appointment():
    items = []
    cursor.execute("select * from appointment")
    items = cursor.fetchall()
    return items

@app.get("/appointment/{id}")
def get_single_appointment(id: int):
    cursor.execute("select * from appointment where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Appointment not found"
        }
    
@app.put("/appointment/{id}")
def update_appointment(id: int, appointment: Appointment):
    cursor.execute("select * from appointment where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Appointment not found"
        }
    
    cursor.execute("select * from doctor where id=%s", (appointment.doctor_id,))
    doctor = cursor.fetchone()
    if not doctor:
        return {
            "message": "Doctor not found"
        }
    
    cursor.execute("select * from patient where id=%s", (appointment.patient_id,))
    patient = cursor.fetchone()
    if not patient:
        return {
            "message": "Patient not found"
        }
    
    cursor.execute("select * from appointment where doctor_id=%s and appointment_date=%s and start_time=%s and id != %s", (appointment.doctor_id, appointment.appointment_date, appointment.start_time, id))
    doctor_conflict = cursor.fetchone()
    if doctor_conflict:
        return {
            "message": "Doctor already has an appointment at this time"
        }
    
    cursor.execute("select * from appointment where patient_id=%s and appointment_date=%s and id != %s", (appointment.patient_id, appointment.appointment_date, id))
    patient_conflict = cursor.fetchone()
    if patient_conflict:
        return {
            "message": "Patient already has an appointment on this date"
        }
    
    start = datetime.combine(date.today(), appointment.start_time)
    end = datetime.combine(date.today(), appointment.end_time)
    if end <= start:
        return {
            "message": "End time must be greater than start time"
        }
    
    duration = end - start
    if duration.total_seconds() != 3600:
        return {
            "message": "Appointment duration must be exactly 1 hour"
        }
    
    query = "update appointment set doctor_id=%s, patient_id=%s, appointment_date=%s, start_time=%s, end_time=%s, visit_reason=%s, token_number=%s where id=%s"
    values = (appointment.doctor_id, appointment.patient_id, appointment.appointment_date, appointment.start_time, appointment.end_time, appointment.visit_reason, appointment.token_number, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Appointment updated successfully"
    }

@app.delete("/appointment/{id}")
def delete_appointment(id: int):
    cursor.execute("select * from appointment where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Appointment not found"
        }
    cursor.execute("delete from appointment where id=%s", (id,))
    conn.commit()
    return {
        "message": "Appointment deleted successfully"
    }


# ---------------------- Prescription API --------------------

class Prescription(BaseModel):
    diagnosis_details: str
    appointment_id: int

@app.post("/prescription")
def create_prescription(prescription: Prescription):
    cursor.execute("select * from appointment where id=%s", (prescription.appointment_id,))
    appointment = cursor.fetchone()
    if not appointment:
        return {
            "message": "Appointment not found"
        }
    
    cursor.execute("select * from prescription where appointment_id=%s", (prescription.appointment_id,))
    item = cursor.fetchone()
    if item:
        return {
            "message": "Prescription already exists for this appointment"
        }
    
    query = "Insert into prescription(diagnosis_details, appointment_id) values (%s, %s)"
    values = (prescription.diagnosis_details, prescription.appointment_id)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Prescription Created Successfully"
}

@app.get("/prescription")
def get_prescription():
    items = []
    cursor.execute("select * from prescription")
    items = cursor.fetchall()
    return items

@app.get("/prescription/{id}")
def get_single_prescription(id: int):
    cursor.execute("select * from prescription where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Prescription not found"
        }
    
@app.put("/prescription/{id}")
def update_prescription(id: int, prescription: Prescription):
    cursor.execute("select * from prescription where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Prescription not found"
        }

    cursor.execute("select * from appointment where id=%s", (prescription.appointment_id,))
    appointment = cursor.fetchone()
    if not appointment:
        return {
            "message": "Appointment not found"
        }
    
    cursor.execute("select * from prescription where appointment_id=%s and id != %s", (prescription.appointment_id, id))
    item = cursor.fetchone()
    if item:
        return {
            "message": "Prescription already exists for this appointment"
        }
    
    query = "update prescription set diagnosis_details=%s, appointment_id=%s where id=%s"
    values = (prescription.diagnosis_details, prescription.appointment_id, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Prescription updated successfully"
    }

@app.delete("/prescription/{id}")
def delete_prescription(id: int):
    cursor.execute("select * from prescription where id=%s", (id,))
    item = cursor.fetchone()

    if not item:
        return {
            "message": "Prescription not found"
        }
    
    cursor.execute("delete from prescription where id=%s", (id,))
    conn.commit()
    return {
        "message": "Prescription deleted successfully"
    }


# --------------------- Prescription_Medicine ------------------

class Prescription_Medicine(BaseModel):
    prescription_id: int
    medicine_id: int

@app.post("/prescription_medicine")
def create_prescription_medicine(prescription_medicine: Prescription_Medicine):
    query = "Insert into prescription_medicine(prescription_id, medicine_id) values (%s, %s)"
    values = (prescription_medicine.prescription_id, prescription_medicine.medicine_id)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Prescription_Medicine Added Successfully"
}

@app.get("/prescription_medicine")
def get_prescription_medicine():
    items = []
    cursor.execute("select * from prescription_medicine")
    items = cursor.fetchall()
    return items

@app.get("/prescription_medicine/{prescription_id}/{medicine_id}")
def get_single_prescription_medicine(prescription_id: int, medicine_id: int):
    cursor.execute("select * from prescription_medicine where prescription_id=%s and medicine_id=%s", (prescription_id, medicine_id))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Prescription_Medicine not found"
        }
    
@app.put("/prescription_medicine/{prescription_id}/{medicine_id}")
def update_prescription_medicine(prescription_id: int, medicine_id: int, prescription_medicine: Prescription_Medicine):
    cursor.execute("select * from prescription_medicine where prescription_id=%s and medicine_id=%s", (prescription_id, medicine_id))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Prescription_Medicine not found"
        }
    
    query = "update prescription_medicine set prescription_id=%s, medicine_id=%s where prescription_id=%s and medicine_id=%s"
    values = (prescription_medicine.prescription_id, prescription_medicine.medicine_id, prescription_id, medicine_id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Prescription_Medicine updated successfully"
    }

@app.delete("/prescription_medicine/{prescription_id}/{medicine_id}")
def delete_prescription_medicine(prescription_id: int, medicine_id: int):
    cursor.execute("select * from prescription_medicine where prescription_id=%s and medicine_id=%s", (prescription_id, medicine_id))
    item = cursor.fetchone()

    if not item:
        return {
            "message": "Prescription_Medicine not found"
        }

    cursor.execute("delete from prescription_medicine where prescription_id=%s and medicine_id=%s", (prescription_id, medicine_id))
    conn.commit()
    return {
        "message": "Prescription_Medicine deleted successfully"
    }          


# ----------------------- Payment API -------------------

class Labtest(BaseModel):
    test_name: str
    test_result: str
    test_cost: float
    test_date: date

@app.post("/labtest")
def create_labtest(labtest: Labtest):
    query = "Insert into labtest(test_name, test_result, test_cost, test_date) values (%s, %s, %s, %s)"
    values = (labtest.test_name, labtest.test_result, labtest.test_cost, labtest.test_date)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Labtest Added Successfully"
}

@app.get("/labtest")
def get_labtest():
    items = []
    cursor.execute("select * from labtest")
    items = cursor.fetchall()
    return items

@app.get("/labtest/{id}")
def get_single_labtest(id: int):
    cursor.execute("select * from labtest where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "Labtest not found"
        }
    
@app.put("/labtest/{id}")
def update_labtest(id: int, labtest: Labtest):
    cursor.execute("select * from labtest where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Labtest not found"
        }
    query = "update labtest set test_name=%s, test_result=%s, test_cost=%s, test_date=%s where id=%s"
    values = (labtest.test_name, labtest.test_result, labtest.test_cost, labtest.test_date, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Labtest updated successfully"
    }

@app.delete("/labtest/{id}")
def delete_labtest(id: int):
    cursor.execute("select * from labtest where id=%s", (id,))
    item = cursor.fetchone()

    if not item:
        return {
            "message": "Labtest not found"
        }

    cursor.execute("delete from labtest where id=%s", (id,))
    conn.commit()
    return {
        "message": "Labtest deleted successfully"
    }

# -------------------- Payment API -------------------

class Payment(BaseModel):
    amount_paid: float
    payment_method: str
    payment_date: date

@app.post("/payment")
def create_payment(payment: Payment):
    query = "Insert into payment(amount_paid, payment_method, payment_date) values (%s, %s, %s)"
    values = (payment.amount_paid, payment.payment_method, payment.payment_date)

    cursor.execute(query, values)
    conn.commit()

    return {
        "message": "Payment Added Successfully"
}

@app.get("/payment")
def get_payment():
    items = []
    cursor.execute("select * from payment")
    items = cursor.fetchall()
    return items

@app.get("/payment/{id}")
def get_single_payment(id: int):
    cursor.execute("select * from payment where id=%s", (id,))
    item = cursor.fetchone()
    if item:
        return item
    if not item:
        return {
            "message": "payment not found"
        }
    
@app.put("/payment/{id}")
def update_payment(id: int, payment: Payment):
    cursor.execute("select * from payment where id=%s", (id,))
    item = cursor.fetchone()
    if not item:
        return {
            "message": "Payment not found"
        }
    query = "update payment set amount_paid=%s, payment_method=%s, payment_date=%s where id=%s"
    values = (payment.amount_paid, payment.payment_method, payment.payment_date, id)
    
    cursor.execute(query, values)
    conn.commit()
    return {
        "message": "Payment updated successfully"
    }

@app.delete("/payment/{id}")
def delete_payment(id: int):
    cursor.execute("select * from payment where id=%s", (id,))
    item = cursor.fetchone()

    if not item:
        return {
            "message": "Payment not found"
        }

    cursor.execute("delete from payment where id=%s", (id,))
    conn.commit()
    return {
        "message": "Payment deleted successfully"
    }