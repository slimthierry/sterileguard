from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class InstrumentCreate(BaseModel):
    code: str
    name: str
    type: str
    category: Optional[str] = None
    department_id: Optional[int] = None
    max_sterilization_cycles: int = 500


class InstrumentUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    category: Optional[str] = None
    department_id: Optional[int] = None
    status: Optional[str] = None
    max_sterilization_cycles: Optional[int] = None
    next_maintenance_date: Optional[datetime] = None


class InstrumentResponse(BaseModel):
    id: int
    code: str
    name: str
    type: str
    category: Optional[str]
    department_id: Optional[int]
    sterilization_cycle_count: int
    max_sterilization_cycles: int
    status: str
    last_sterilization_date: Optional[datetime]
    next_maintenance_date: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


class InstrumentListResponse(BaseModel):
    items: list[InstrumentResponse]
    total: int


class AutoclaveCreate(BaseModel):
    name: str
    model: Optional[str] = None
    serial_number: str
    location: Optional[str] = None
    department_id: Optional[int] = None


class AutoclaveUpdate(BaseModel):
    name: Optional[str] = None
    model: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    next_maintenance_date: Optional[datetime] = None


class AutoclaveResponse(BaseModel):
    id: int
    name: str
    model: Optional[str]
    serial_number: str
    location: Optional[str]
    department_id: Optional[int]
    last_maintenance_date: Optional[datetime]
    next_maintenance_date: Optional[datetime]
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
