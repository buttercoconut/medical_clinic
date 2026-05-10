# Placeholder service for doctors
from typing import List, Optional
from ..models.doctor import Doctor
from datetime import datetime

class DoctorService:
    _doctors: List[Doctor] = []
    _id_counter: int = 1

    async def create(self, doctor: Doctor) -> Doctor:
        doctor.id = self._id_counter
        self._id_counter += 1
        doctor.created_at = datetime.utcnow()
        doctor.updated_at = datetime.utcnow()
        self._doctors.append(doctor)
        return doctor

    async def list_all(self) -> List[Doctor]:
        return self._doctors

    async def get(self, doctor_id: int) -> Optional[Doctor]:
        for d in self._doctors:
            if d.id == doctor_id:
                return d
        return None

    async def update(self, doctor_id: int, doctor: Doctor) -> Optional[Doctor]:
        existing = await self.get(doctor_id)
        if not existing:
            return None
        doctor.id = doctor_id
        doctor.created_at = existing.created_at
        doctor.updated_at = datetime.utcnow()
        self._doctors = [doctor if d.id == doctor_id else d for d in self._doctors]
        return doctor

    async def delete(self, doctor_id: int) -> bool:
        before = len(self._doctors)
        self._doctors = [d for d in self._doctors if d.id != doctor_id]
        return len(self._doctors) < before
