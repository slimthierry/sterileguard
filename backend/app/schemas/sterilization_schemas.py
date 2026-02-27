from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class SterilizationCycleCreate(BaseModel):
    batch_number: str
    autoclave_id: int
    cycle_type: str
    temperature_celsius: float
    pressure_bar: float
    duration_minutes: int
    instrument_ids: list[int]
    started_at: datetime


class SterilizationCycleUpdate(BaseModel):
    biological_indicator_result: Optional[str] = None
    chemical_indicator_result: Optional[str] = None
    status: Optional[str] = None
    completed_at: Optional[datetime] = None


class SterilizationCycleValidate(BaseModel):
    biological_indicator_result: str
    chemical_indicator_result: str


class SterilizationCycleResponse(BaseModel):
    id: int
    batch_number: str
    autoclave_id: int
    cycle_type: str
    temperature_celsius: float
    pressure_bar: float
    duration_minutes: int
    operator_id: int
    biological_indicator_result: str
    chemical_indicator_result: str
    status: str
    started_at: datetime
    completed_at: Optional[datetime]
    validated_by: Optional[int]
    validated_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


class SterilizationCycleDetailResponse(SterilizationCycleResponse):
    instrument_ids: list[int] = []


class SterilizationCycleListResponse(BaseModel):
    items: list[SterilizationCycleResponse]
    total: int
