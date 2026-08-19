from database import Base, engine, get_db
from fastapi import Depends, FastAPI
from schemas import ClinicCreate, ClinicDetailResponse, DoctorResponse, DoctorUpdate
from service import (
    create_clinic_service,
    delete_license_service,
    get_clinic_detail_service,
    update_doctor_service,
)
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Medical Management API")

@app.post("/clinics", response_model=ClinicDetailResponse, status_code=201)
def create_clinic(data: ClinicCreate, db: Session = Depends(get_db)):
    return create_clinic_service(db, data)

@app.get(
    "/clinics/{clinic_id}",
    response_model=ClinicDetailResponse,
    status_code=200,
)
def get_clinic_detail(clinic_id: int, db: Session = Depends(get_db)):
    return get_clinic_detail_service(db, clinic_id)

@app.patch("/doctors/{doctor_id}", response_model=DoctorResponse, status_code=200)
def update_doctor(
    doctor_id: int, data: DoctorUpdate, db: Session = Depends(get_db)
):
    return update_doctor_service(db, doctor_id, data)

@app.delete("/licenses/{license_id}", status_code=200)
def delete_license(license_id: int, db: Session = Depends(get_db)):
    return delete_license_service(db, license_id)