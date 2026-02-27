from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class DepartmentCreate(BaseModel):
    name: str
    code: str
    type: str
    bed_count: int = 0


class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    bed_count: Optional[int] = None


class DepartmentResponse(BaseModel):
    id: int
    name: str
    code: str
    type: str
    bed_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class DepartmentWithStatsResponse(DepartmentResponse):
    infection_count: int = 0
    infection_rate: float = 0.0
    instrument_count: int = 0


class DepartmentListResponse(BaseModel):
    items: list[DepartmentResponse]
    total: int
