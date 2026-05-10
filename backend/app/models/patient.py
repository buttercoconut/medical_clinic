from pydantic import BaseModel, Field
from datetime import date

class Patient(BaseModel):
    id: int | None = Field(None, description="Patient ID")
    first_name: str = Field(..., description="First name")
    last_name: str = Field(..., description="Last name")
    date_of_birth: date = Field(..., description="Date of birth")
    gender: str = Field(..., description="Gender", regex="^(Male|Female|Other)$")
    phone: str = Field(..., description="Contact phone")
    email: str | None = Field(None, description="Email address")
    address: str | None = Field(None, description="Residential address")
    created_at: date | None = Field(None, description="Record creation date")
    updated_at: date | None = Field(None, description="Record update date")

    class Config:
        orm_mode = True
