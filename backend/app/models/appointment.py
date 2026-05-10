from pydantic import BaseModel, Field
from datetime import datetime

class Appointment(BaseModel):
    id: int | None = Field(None, description="Appointment ID")
    patient_id: int
    doctor_id: int
    appointment_datetime: datetime
    duration_minutes: int = Field(..., gt=0)
    reason: str | None = None
    status: str = Field("Scheduled", regex="^(Scheduled|Completed|Cancelled)$")
    created_at: datetime | None = None
    updated_at: datetime | None = None

    class Config:
        orm_mode = True
