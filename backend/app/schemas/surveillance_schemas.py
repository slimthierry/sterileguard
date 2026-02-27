from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class InfectionRateByDepartment(BaseModel):
    department_id: int
    department_name: str
    infection_count: int
    patient_days: int
    rate_per_1000: float
    benchmark: float


class InfectionRateByType(BaseModel):
    infection_type: str
    count: int
    percentage: float


class InfectionRateByOrganism(BaseModel):
    organism: str
    count: int
    percentage: float


class InfectionTrend(BaseModel):
    period: str
    infection_count: int
    rate_per_1000: float


class DepartmentHeatmapData(BaseModel):
    department_id: int
    department_name: str
    infection_type: str
    count: int
    severity: str


class SurveillanceDashboard(BaseModel):
    rates_by_department: list[InfectionRateByDepartment]
    rates_by_type: list[InfectionRateByType]
    rates_by_organism: list[InfectionRateByOrganism]
    trends: list[InfectionTrend]
    heatmap: list[DepartmentHeatmapData]
    total_infections: int
    nosocomial_percentage: float
    period_start: datetime
    period_end: datetime
