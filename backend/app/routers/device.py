# app/routers/device.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import DeviceCreate, Device
from app.crud import device as device_crud
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=Device, status_code=status.HTTP_201_CREATED)
def create_device(device: DeviceCreate, db: Session = Depends(get_db)):
    return device_crud.create_device(db, device)

@router.get("/{device_id}", response_model=Device)
def read_device(device_id: int, db: Session = Depends(get_db)):
    db_device = device_crud.get_device(db, device_id)
    if db_device is None:
        raise HTTPException(status_code=404, detail="Device not found")
    return db_device

@router.get("/", response_model=list[Device])
def read_devices(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return device_crud.get_devices(db, skip=skip, limit=limit)
