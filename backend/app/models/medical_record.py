from pydantic import BaseModel, Field
from datetime import datetime

class MedicalRecord(BaseModel):
    id: int | None = Field(None, description="Record ID")
    patient_id: int
    doctor_id: int
    visit_date: datetime
    diagnosis: str
    treatment: str
    notes: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    class Config:
        orm_mode = True
