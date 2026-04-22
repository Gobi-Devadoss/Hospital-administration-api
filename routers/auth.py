from fastapi import APIRouter, HTTPException
from core.security import create_access_token
from core.dependency import get_current_user
from fastapi import Depends

router = APIRouter()

@router.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "admin":
        token = create_access_token({"sub": username})
        return {"access_token": token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

def verify_token(current_user: dict = Depends(get_current_user)):
    return current_user