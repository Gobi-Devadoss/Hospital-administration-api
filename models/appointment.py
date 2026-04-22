from sqlalchemy import Column, String, DateTime
from sqlalchemy.orm import relationship
from database import Base
import uuid

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    doctor_id = Column(String)
    patient_id = Column(String)
    appointment_date = Column(DateTime)
    status = Column(String, default="Scheduled")
    doctor = relationship("Doctor")
    patient = relationship("Patient")