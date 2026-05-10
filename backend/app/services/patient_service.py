# Placeholder service layer
# In a production system this would interact with a database via an ORM
# For the purpose of this template we keep an in-memory list

from typing import List, Optional
from ..models.patient import Patient
from datetime import datetime

class PatientService:
    _patients: List[Patient] = []
    _id_counter: int = 1

    async def create(self, patient: Patient) -> Patient:
        patient.id = self._id_counter
        self._id_counter += 1
        patient.created_at = datetime.utcnow()
        patient.updated_at = datetime.utcnow()
        self._patients.append(patient)
        return patient

    async def list_all(self) -> List[Patient]:
        return self._patients

    async def get(self, patient_id: int) -> Optional[Patient]:
        for p in self._patients:
            if p.id == patient_id:
                return p
        return None

    async def update(self, patient_id: int, patient: Patient) -> Optional[Patient]:
        existing = await self.get(patient_id)
        if not existing:
            return None
        patient.id = patient_id
        patient.created_at = existing.created_at
        patient.updated_at = datetime.utcnow()
        self._patients = [patient if p.id == patient_id else p for p in self._patients]
        return patient

    async def delete(self, patient_id: int) -> bool:
        before = len(self._patients)
        self._patients = [p for p in self._patients if p.id != patient_id]
        return len(self._patients) < before
