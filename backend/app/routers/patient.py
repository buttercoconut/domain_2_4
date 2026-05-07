# app/routers/patient.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import PatientCreate, Patient
from app.crud import patient as patient_crud
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=Patient, status_code=status.HTTP_201_CREATED)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    return patient_crud.create_patient(db, patient)

@router.get("/{patient_id}", response_model=Patient)
def read_patient(patient_id: int, db: Session = Depends(get_db)):
    db_patient = patient_crud.get_patient(db, patient_id)
    if db_patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    return db_patient

@router.get("/", response_model=list[Patient])
def read_patients(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return patient_crud.get_patients(db, skip=skip, limit=limit)
