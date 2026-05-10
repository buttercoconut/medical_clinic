from fastapi import APIRouter, HTTPException, Depends
from typing import List
from datetime import datetime, timedelta
from ..models.patient import Patient
from ..services.patient_service import PatientService

router = APIRouter()

# Dependency injection placeholder
patient_service = PatientService()

@router.post("/", response_model=Patient)
async def create_patient(patient: Patient):
    return await patient_service.create(patient)

@router.get("/", response_model=List[Patient])
async def list_patients():
    return await patient_service.list_all()

@router.get("/{patient_id}", response_model=Patient)
async def get_patient(patient_id: int):
    patient = await patient_service.get(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient

@router.put("/{patient_id}", response_model=Patient)
async def update_patient(patient_id: int, patient: Patient):
    updated = await patient_service.update(patient_id, patient)
    if not updated:
        raise HTTPException(status_code=404, detail="Patient not found")
    return updated

@router.delete("/{patient_id}")
async def delete_patient(patient_id: int):
    deleted = await patient_service.delete(patient_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"detail": "Patient deleted"}
