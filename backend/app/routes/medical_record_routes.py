from fastapi import APIRouter, HTTPException
from typing import List
from ..models.medical_record import MedicalRecord
from ..services.medical_record_service import MedicalRecordService

router = APIRouter()
service = MedicalRecordService()

@router.get("/", response_model=List[MedicalRecord])
async def list_records():
    return service.list_records()

@router.post("/", response_model=MedicalRecord, status_code=201)
async def create_record(record: MedicalRecord):
    return service.create_record(record)

@router.get("/{record_id}", response_model=MedicalRecord)
async def get_record(record_id: int):
    record = service.get_record(record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

@router.put("/{record_id}", response_model=MedicalRecord)
async def update_record(record_id: int, record: MedicalRecord):
    updated = service.update_record(record_id, record)
    if not updated:
        raise HTTPException(status_code=404, detail="Record not found")
    return updated

@router.delete("/{record_id}")
async def delete_record(record_id: int):
    success = service.delete_record(record_id)
    if not success:
        raise HTTPException(status_code=404, detail="Record not found")
    return {"detail": "Record deleted"}
