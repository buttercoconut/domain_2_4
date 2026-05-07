# app/models/patient.py
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    gender = Column(String, nullable=False)
    # One-to-many with Treatment
    treatments = relationship("Treatment", back_populates="patient")

# app/models/treatment.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.database import Base

class Treatment(Base):
    __tablename__ = "treatments"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    parameters = Column(String)  # JSON string for simplicity
    status = Column(String, default="scheduled")
    # Relationship
    patient = relationship("Patient", back_populates="treatments")
    device_id = Column(Integer, ForeignKey("devices.id"))
    device = relationship("Device", back_populates="treatments")

# app/models/device.py
from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String, unique=True, nullable=False)
    firmware_version = Column(String)
    is_online = Column(Boolean, default=False)
    # One-to-many with Treatment
    treatments = relationship("Treatment", back_populates="device")
