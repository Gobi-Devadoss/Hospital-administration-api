from models.patient import Patient
from fastapi import HTTPException

def create_patient(db, data):
    patient = Patient(**data.dict())
    db.add(patient)
    db.commit()
    return patient

def search_patients(db, search: str):
    return db.query(Patient).filter(
        (Patient.name.contains(search)) |
        (Patient.phone.contains(search))
    ).all()