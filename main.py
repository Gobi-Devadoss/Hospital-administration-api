from fastapi import FastAPI
from database import Base, engine
from routers import doctor, patient, appointment, auth
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hospital Administration API", version="1.0.1")

app.include_router(auth.router)
app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(appointment.router)

@app.get("/")
def home():
    return {"message": "Welcome to the Hospital Administration API!"}

@app.get("/")
def home():
    logger.info("Home endpoint called")
    return {"message": "API is running"}