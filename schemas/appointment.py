from pydantic import BaseModel, EmailStr


class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: str


class AppointmentOut(AppointmentCreate):
    id: int
    status: str