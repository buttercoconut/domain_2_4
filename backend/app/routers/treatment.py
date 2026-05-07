# app/routers/treatment.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import TreatmentCreate, Treatment
from app.crud import treatment as treatment_crud
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=Treatment, status_code=status.HTTP_201_CREATED)
def create_treatment(treatment: TreatmentCreate, db: Session = Depends(get_db)):
    return treatment_crud.create_treatment(db, treatment)

@router.get("/{treatment_id}", response_model=Treatment)
def read_treatment(treatment_id: int, db: Session = Depends(get_db)):
    db_treatment = treatment_crud.get_treatment(db, treatment_id)
    if db_treatment is None:
        raise HTTPException(status_code=404, detail="Treatment not found")
    return db_treatment

@router.get("/", response_model=list[Treatment])
def read_treatments(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return treatment_crud.get_treatments(db, skip=skip, limit=limit)
