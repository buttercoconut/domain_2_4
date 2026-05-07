# app/schemas/patient.py
from pydantic import BaseModel, Field
from datetime import date

class PatientBase(BaseModel):
    name: str = Field(..., example="홍길동")
    dob: date = Field(..., example="1980-01-01")
    gender: str = Field(..., example="M")

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int

    class Config:
        orm_mode = True

# app/schemas/treatment.py
from pydantic import BaseModel, Field
from datetime import datetime

class TreatmentBase(BaseModel):
    patient_id: int
    start_time: datetime
    parameters: str

class TreatmentCreate(TreatmentBase):
    pass

class Treatment(TreatmentBase):
    id: int
    end_time: datetime | None
    status: str
    device_id: int | None

    class Config:
        orm_mode = True

# app/schemas/device.py
from pydantic import BaseModel, Field

class DeviceBase(BaseModel):
    serial_number: str
    firmware_version: str | None = None

class DeviceCreate(DeviceBase):
    pass

class Device(DeviceBase):
    id: int
    is_online: bool

    class Config:
        orm_mode = True
