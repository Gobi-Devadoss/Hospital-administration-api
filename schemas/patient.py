from pydantic import BaseModel, EmailStr, Field

class PatientCreate(BaseModel):
    name: str
    age: int = Field(..., gt=0)
    email: EmailStr

class PatientResponse(PatientCreate):
    id: str

    model_config = {"from_attributes": True}
