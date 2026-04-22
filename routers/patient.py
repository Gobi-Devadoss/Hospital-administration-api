from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.dependency import get_current_user
from database import SessionLocal
from models.doctor import Doctor
from models.patient import Patient
from schemas import doctor, patient
from schemas import patient
from schemas.patient import PatientCreate, PatientResponse
from routers.auth import verify_token

router = APIRouter(prefix="/patients", dependencies=[Depends(verify_token)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_patient(data: PatientCreate, db: Session = Depends(get_db)):
    patient = Patient(**data.model_dump())
    db.add(patient)
    db.commit()
    return patient

@router.get("/")
def get_patients(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    query = db.query(Patient)
    return query.offset(skip).limit(limit).all()

@router.put("/{patient_id}")
def update_patient(patient_id: str, data: PatientCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).get(patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    for key, value in data.model_dump().items():
        setattr(patient, key, value)
    db.commit()
    return patient

@router.delete("/{patient_id}")
def delete_patient(patient_id: str, db: Session = Depends(get_db)):
    patient = db.query(Patient).get(patient_id)
    if not patient:
        raise HTTPException(404, "Patient not found")
    db.delete(patient)
    db.commit()
    return {"message": "Deleted"}

@router.get("/filter/")
def filter_patients(name: str, db: Session = Depends(get_db)):
    return patient.get_by_name(db, name)

@router.patch("/{patient_id}/toggle")
def toggle_patient(patient_id: int, db: Session = Depends(get_db)):
    pat = patient.toggle_active(db, patient_id)
    if not pat:
        raise HTTPException(status_code=404, detail="Patient not found")
    return pat

@router.get("/")
def get_patients(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    doctors = doctor.get_all(db)
    return doctors[skip: skip + limit]