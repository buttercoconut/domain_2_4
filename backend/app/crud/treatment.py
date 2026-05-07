# app/crud/treatment.py
from sqlalchemy.orm import Session
from app.models import Treatment
from app.schemas import TreatmentCreate


def create_treatment(db: Session, treatment: TreatmentCreate):
    db_treatment = Treatment(**treatment.dict())
    db.add(db_treatment)
    db.commit()
    db.refresh(db_treatment)
    return db_treatment


def get_treatment(db: Session, treatment_id: int):
    return db.query(Treatment).filter(Treatment.id == treatment_id).first()


def get_treatments(db: Session, skip: int = 0, limit: int = 10):
    return db.query(Treatment).offset(skip).limit(limit).all()
