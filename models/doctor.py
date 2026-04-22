from sqlalchemy import Column, String, Boolean
from database import Base
import uuid

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)
    specialization = Column(String)
    email = Column(String, unique=True)
    is_active = Column(Boolean, default=True)