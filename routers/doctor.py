from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.dependency import get_current_user
from database import SessionLocal
from models import doctor
from models.doctor import Doctor
from schemas.doctor import DoctorCreate
from routers.auth import verify_token

router = APIRouter(prefix="/doctors", dependencies=[Depends(verify_token)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_doctor(data: DoctorCreate, db: Session = Depends(get_db)):
    doctor = Doctor(**data.dict())
    db.add(doctor)
    db.commit()
    return doctor

@router.get("/")
def get_doctors(skip: int = 0, limit: int = 10, specialization: str = None, db: Session = Depends(get_db)):
    query = db.query(Doctor)
    if specialization:
        query = query.filter(Doctor.specialization == specialization)
    return query.offset(skip).limit(limit).all()

@router.put("/{doctor_id}")
def update_doctor(doctor_id: str, data: DoctorCreate, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).get(doctor_id)
    if not doctor:
        raise HTTPException(404, "Doctor not found")
    for key, value in data.dict().items():
        setattr(doctor, key, value)
    db.commit()
    return doctor

@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: str, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).get(doctor_id)
    if not doctor:
        raise HTTPException(404, "Doctor not found")
    db.delete(doctor)
    db.commit()
    return {"message": "Deleted"}

@router.get("/filter/")
def filter_doctors(specialization: str, db: Session = Depends(get_db)):
    return doctor.get_by_specialization(db, specialization)

@router.patch("/{doctor_id}/toggle")
def toggle_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doc = doctor.toggle_active(db, doctor_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doc

@router.get("/")
def get_doctors(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    doctors = doctor.get_all(db)
    return doctors[skip: skip + limit]