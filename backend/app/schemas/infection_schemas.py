from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class InfectionCaseCreate(BaseModel):
    patient_ipp: str
    patient_name: str
    department_id: int
    infection_type: str
    organism: Optional[str] = None
    icd10_code: Optional[str] = None
    detection_date: datetime
    source: str = "nosocomial"
    linked_instrument_id: Optional[int] = None
    notes: Optional[str] = None


class InfectionCaseUpdate(BaseModel):
    infection_type: Optional[str] = None
    organism: Optional[str] = None
    icd10_code: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    linked_instrument_id: Optional[int] = None
    notes: Optional[str] = None


class InfectionCaseResponse(BaseModel):
    id: int
    patient_ipp: str
    patient_name: str
    department_id: int
    infection_type: str
    organism: Optional[str]
    icd10_code: Optional[str]
    detection_date: datetime
    source: str
    status: str
    linked_instrument_id: Optional[int]
    notes: Optional[str]
    reported_by: int
    created_at: datetime

    class Config:
        from_attributes = True


class InfectionCaseListResponse(BaseModel):
    items: list[InfectionCaseResponse]
    total: int
