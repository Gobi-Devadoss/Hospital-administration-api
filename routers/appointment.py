from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.dependency import get_current_user
from database import get_db
from models import appointment
from models.appointment import Appointment
from schemas.appointment import AppointmentCreate

router = APIRouter(prefix="/appointments")

@router.post("/")
def create_appointment(data: AppointmentCreate, db: Session = Depends(get_db)):
    appointment = Appointment(**data.model_dump())
    db.add(appointment)
    db.commit()
    return appointment

@router.get("/")
def get_appointments(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    appointments = appointment.get_all(db)
    return appointments[skip: skip + limit]



@router.get("/doctor/{doctor_id}")
def get_by_doctor(doctor_id: int, db: Session = Depends(get_db)):
    return appointment.get_by_doctor(db, doctor_id)



@router.get("/patient/{patient_id}")
def get_by_patient(patient_id: int, db: Session = Depends(get_db)):
    return appointment.get_by_patient(db, patient_id)



@router.patch("/{appointment_id}/cancel")
def cancel_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appt = appointment.cancel(db, appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appt