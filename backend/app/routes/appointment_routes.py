from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime, timedelta
from ..models.appointment import Appointment
from ..services.appointment_service import AppointmentService

router = APIRouter()

appointment_service = AppointmentService()

@router.post("/", response_model=Appointment)
async def create_appointment(appointment: Appointment):
    return await appointment_service.create(appointment)

@router.get("/", response_model=List[Appointment])
async def list_appointments():
    return await appointment_service.list_all()

@router.get("/{appointment_id}", response_model=Appointment)
async def get_appointment(appointment_id: int):
    appt = await appointment_service.get(appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appt

@router.put("/{appointment_id}", response_model=Appointment)
async def update_appointment(appointment_id: int, appointment: Appointment):
    updated = await appointment_service.update(appointment_id, appointment)
    if not updated:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return updated

@router.delete("/{appointment_id}")
async def delete_appointment(appointment_id: int):
    deleted = await appointment_service.delete(appointment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return {"detail": "Appointment deleted"}
