from fastapi import FastAPI
from .routes import patient_routes, doctor_routes, appointment_routes, medical_record_routes

app = FastAPI(title="Medical Clinic API")

# Include routers
app.include_router(patient_routes.router, prefix="/patients", tags=["patients"])
app.include_router(doctor_routes.router, prefix="/doctors", tags=["doctors"])
app.include_router(appointment_routes.router, prefix="/appointments", tags=["appointments"])
app.include_router(medical_record_routes.router, prefix="/medical_records", tags=["medical_records"])

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
