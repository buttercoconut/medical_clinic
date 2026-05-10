from typing import List
from ..models.medical_record import MedicalRecord

class MedicalRecordService:
    def __init__(self):
        self._records: List[MedicalRecord] = []
        self._next_id = 1

    def list_records(self) -> List[MedicalRecord]:
        return self._records

    def create_record(self, record: MedicalRecord) -> MedicalRecord:
        record.id = self._next_id
        self._next_id += 1
        self._records.append(record)
        return record

    def get_record(self, record_id: int) -> MedicalRecord | None:
        for r in self._records:
            if r.id == record_id:
                return r
        return None

    def update_record(self, record_id: int, record: MedicalRecord) -> MedicalRecord | None:
        existing = self.get_record(record_id)
        if not existing:
            return None
        record.id = record_id
        self._records = [record if r.id == record_id else r for r in self._records]
        return record

    def delete_record(self, record_id: int) -> bool:
        before = len(self._records)
        self._records = [r for r in self._records if r.id != record_id]
        return len(self._records) < before
