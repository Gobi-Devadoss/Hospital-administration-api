from sqlalchemy.orm import Session
from models.doctor import Doctor
from fastapi import HTTPException

def create_doctor(db: Session, data):
    doctor = Doctor(**data.dict())
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor


def get_doctors(db: Session, skip=0, limit=10, specialization=None):
    query = db.query(Doctor)
    if specialization:
        query = query.filter(Doctor.specialization == specialization)
    return query.offset(skip).limit(limit).all()


def get_doctor(db: Session, doctor_id: str):
    doctor = db.query(Doctor).get(doctor_id)
    if not doctor:
        raise HTTPException(404, "Doctor not found")
    return doctor


def update_doctor(db: Session, doctor_id: str, data):
    doctor = get_doctor(db, doctor_id)
    for key, value in data.dict().items():
        setattr(doctor, key, value)
    db.commit()
    return doctor


def delete_doctor(db: Session, doctor_id: str):
    doctor = get_doctor(db, doctor_id)
    db.delete(doctor)
    db.commit()
    return {"message": "Deleted"}


def toggle_doctor_status(db: Session, doctor_id: str):
    doctor = get_doctor(db, doctor_id)
    doctor.is_active = not doctor.is_active
    db.commit()
    return doctor