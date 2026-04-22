from models.appointment import Appointment
from fastapi import HTTPException

def create_appointment(db, data):
    appointment = Appointment(**data.dict())
    db.add(appointment)
    db.commit()
    return appointment

def get_by_doctor(db, doctor_id):
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()

def cancel_appointment(db, appointment_id):
    appt = db.query(Appointment).get(appointment_id)
    if not appt:
        raise HTTPException(404, "Not found")
    appt.status = "Cancelled"
    db.commit()
    return appt