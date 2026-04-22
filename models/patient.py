from sqlalchemy import Column, String, Integer
from database import Base
import uuid

class Patient(Base):
    __tablename__ = "patients"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)
    age = Column(Integer)
    phone = Column(String)