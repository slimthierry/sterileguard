from pydantic import BaseModel


class InfectionRateGauge(BaseModel):
    department_id: int
    department_name: str
    current_rate: float
    benchmark: float
    status: str


class SterilizationComplianceMetric(BaseModel):
    total_cycles: int
    completed_cycles: int
    failed_cycles: int
    compliance_percentage: float


class ExpiringInstrument(BaseModel):
    id: int
    code: str
    name: str
    sterilization_cycle_count: int
    max_sterilization_cycles: int
    remaining_cycles: int


class PendingCycle(BaseModel):
    id: int
    batch_number: str
    cycle_type: str
    status: str
    started_at: str


class AlertItem(BaseModel):
    id: str
    type: str
    message: str
    severity: str
    timestamp: str


class DashboardData(BaseModel):
    infection_rate_gauges: list[InfectionRateGauge]
    sterilization_compliance: SterilizationComplianceMetric
    expiring_instruments: list[ExpiringInstrument]
    pending_cycles: list[PendingCycle]
    alerts: list[AlertItem]
    total_instruments: int
    total_departments: int
    total_infections_this_month: int
