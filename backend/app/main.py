# app/main.py
from fastapi import FastAPI
from app.routers import patient, treatment, device

app = FastAPI(title="Therapy Device Backend API", description="API for managing patients, treatments, and device states.")

# Include routers
app.include_router(patient.router, prefix="/patients", tags=["patients"])
app.include_router(treatment.router, prefix="/treatments", tags=["treatments"])
app.include_router(device.router, prefix="/devices", tags=["devices"])

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
