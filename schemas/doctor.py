from pydantic import BaseModel, EmailStr

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    email: EmailStr

class DoctorResponse(DoctorCreate):
    id: str
    is_active: bool

    model_config = {"from_attributes": True}