from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ..models.doctor import Doctor
from ..services.doctor_service import DoctorService

router = APIRouter()

# Placeholder for actual DB logic
# In a real project we would use an ORM (SQLAlchemy) but for the demo we keep it simple

@router.post("/", response_model=Doctor)
async def create_doctor(doctor: Doctor):
    return await DoctorService().create(doctor)

@router.get("/", response_model=List[Doctor])
async def list_doctors():
    return await DoctorService().list_all()

@router.get("/{doctor_id}", response_model=Doctor)
async def get_doctor(doctor_id: int):
    doctor = await DoctorService().get(doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor

@router.put("/{doctor_id}", response_model=Doctor)
async def update_doctor(doctor_id: int, doctor: Doctor):
    updated = await DoctorService().update(doctor_id, doctor)
    if not updated:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return updated
