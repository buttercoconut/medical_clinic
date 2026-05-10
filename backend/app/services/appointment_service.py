# Placeholder service for appointments
from typing import List, Optional
from ..models.appointment import Appointment
from datetime import datetime, timedelta

class AppointmentService:
    _appointments: List[Appointment] = []
    _id_counter: int = 1

    async def create(self, appointment: Appointment) -> Appointment:
        # Basic conflict check: no overlapping appointments for same doctor
        for appt in self._appointments:
            if appt.doctor_id == appointment.doctor_id:
                appt_start = appt.appointment_datetime
                appt_end = appt_start + timedelta(minutes=appt.duration_minutes)
                new_start = appointment.appointment_datetime
                new_end = new_start + timedelta(minutes=appointment.duration_minutes)
                if not (new_end <= appt_start or new_start >= appt_end):
                    raise ValueError("Appointment time conflicts with existing appointment")
        appointment.id = self._id_counter
        self._id_counter += 1
        appointment.created_at = datetime.utcnow()
        appointment.updated_at = datetime.utcnow()
        self._appointments.append(appointment)
        return appointment

    async def list_all(self) -> List[Appointment]:
        return self._appointments

    async def get(self, appointment_id: int) -> Optional[Appointment]:
        for a in self._appointments:
            if a.id == appointment_id:
                return a
        return None

    async def update(self, appointment_id: int, appointment: Appointment) -> Optional[Appointment]:
        existing = await self.get(appointment_id)
        if not existing:
            return None
        appointment.id = appointment_id
        appointment.created_at = existing.created_at
        appointment.updated_at = datetime.utcnow()
        self._appointments = [appointment if a.id == appointment_id else a for a in self._appointments]
        return appointment

    async def delete(self, appointment_id: int) -> bool:
        before = len(self._appointments)
        self._appointments = [a for a in self._appointments if a.id != appointment_id]
        return len(self._appointments) < before
