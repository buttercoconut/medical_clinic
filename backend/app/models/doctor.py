from pydantic import BaseModel, Field
from datetime import datetime

class Doctor(BaseModel):
    id: int | None = Field(None, description="Doctor ID")
    first_name: str
    last_name: str
    specialty: str
    phone: str
    email: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    class Config:
        orm_mode = True
