from datetime import datetime, timedelta, timezone

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.settings import settings
from app.models.department_models import Department
from app.models.infection_models import InfectionCase
from app.models.instrument_models import Instrument
from app.models.sterilization_models import SterilizationCycle
from app.schemas.dashboard_schemas import (
    AlertItem,
    DashboardData,
    ExpiringInstrument,
    InfectionRateGauge,
    PendingCycle,
    SterilizationComplianceMetric,
)
from app.utils.infection_rates import calculate_infection_rate


class DashboardService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_dashboard(self) -> DashboardData:
        now = datetime.now(timezone.utc)
        month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

        infection_gauges = await self._get_infection_rate_gauges(month_start, now)
        compliance = await self._get_sterilization_compliance(month_start, now)
        expiring = await self._get_expiring_instruments()
        pending = await self._get_pending_cycles()
        alerts = await self._get_alerts()

        instruments_count = await self.db.execute(select(func.count(Instrument.id)))
        departments_count = await self.db.execute(select(func.count(Department.id)))

        infections_month = await self.db.execute(
            select(func.count(InfectionCase.id)).where(
                InfectionCase.detection_date >= month_start
            )
        )

        return DashboardData(
            infection_rate_gauges=infection_gauges,
            sterilization_compliance=compliance,
            expiring_instruments=expiring,
            pending_cycles=pending,
            alerts=alerts,
            total_instruments=instruments_count.scalar() or 0,
            total_departments=departments_count.scalar() or 0,
            total_infections_this_month=infections_month.scalar() or 0,
        )

    async def _get_infection_rate_gauges(
        self, period_start: datetime, period_end: datetime
    ) -> list[InfectionRateGauge]:
        departments = await self.db.execute(select(Department))
        gauges = []
        days = (period_end - period_start).days or 1

        for dept in departments.scalars().all():
            count_result = await self.db.execute(
                select(func.count(InfectionCase.id)).where(
                    and_(
                        InfectionCase.department_id == dept.id,
                        InfectionCase.detection_date >= period_start,
                        InfectionCase.detection_date <= period_end,
                    )
                )
            )
            infection_count = count_result.scalar() or 0
            patient_days = dept.bed_count * days
            rate = calculate_infection_rate(infection_count, patient_days)
            benchmark = settings.NATIONAL_BENCHMARK_INFECTION_RATE

            status = "good" if rate <= benchmark else "warning" if rate <= benchmark * 1.5 else "critical"

            gauges.append(InfectionRateGauge(
                department_id=dept.id,
                department_name=dept.name,
                current_rate=rate,
                benchmark=benchmark,
                status=status,
            ))

        return gauges

    async def _get_sterilization_compliance(
        self, period_start: datetime, period_end: datetime
    ) -> SterilizationComplianceMetric:
        total_result = await self.db.execute(
            select(func.count(SterilizationCycle.id)).where(
                SterilizationCycle.started_at >= period_start
            )
        )
        total = total_result.scalar() or 0

        completed_result = await self.db.execute(
            select(func.count(SterilizationCycle.id)).where(
                and_(
                    SterilizationCycle.started_at >= period_start,
                    SterilizationCycle.status.in_(["completed", "validated"]),
                )
            )
        )
        completed = completed_result.scalar() or 0

        failed_result = await self.db.execute(
            select(func.count(SterilizationCycle.id)).where(
                and_(
                    SterilizationCycle.started_at >= period_start,
                    SterilizationCycle.status == "failed",
                )
            )
        )
        failed = failed_result.scalar() or 0

        compliance = (completed / total * 100) if total > 0 else 100.0

        return SterilizationComplianceMetric(
            total_cycles=total,
            completed_cycles=completed,
            failed_cycles=failed,
            compliance_percentage=round(compliance, 1),
        )

    async def _get_expiring_instruments(self) -> list[ExpiringInstrument]:
        threshold = 50
        result = await self.db.execute(
            select(Instrument)
            .where(
                (Instrument.max_sterilization_cycles - Instrument.sterilization_cycle_count) <= threshold
            )
            .where(Instrument.status != "retired")
            .order_by(
                (Instrument.max_sterilization_cycles - Instrument.sterilization_cycle_count).asc()
            )
            .limit(10)
        )
        instruments = result.scalars().all()

        return [
            ExpiringInstrument(
                id=i.id,
                code=i.code,
                name=i.name,
                sterilization_cycle_count=i.sterilization_cycle_count,
                max_sterilization_cycles=i.max_sterilization_cycles,
                remaining_cycles=i.max_sterilization_cycles - i.sterilization_cycle_count,
            )
            for i in instruments
        ]

    async def _get_pending_cycles(self) -> list[PendingCycle]:
        result = await self.db.execute(
            select(SterilizationCycle)
            .where(SterilizationCycle.status.in_(["in_progress", "completed"]))
            .order_by(SterilizationCycle.started_at.desc())
            .limit(10)
        )
        cycles = result.scalars().all()

        return [
            PendingCycle(
                id=c.id,
                batch_number=c.batch_number,
                cycle_type=c.cycle_type,
                status=c.status,
                started_at=c.started_at.isoformat(),
            )
            for c in cycles
        ]

    async def _get_alerts(self) -> list[AlertItem]:
        alerts = []
        now = datetime.now(timezone.utc)

        failed_result = await self.db.execute(
            select(SterilizationCycle)
            .where(
                and_(
                    SterilizationCycle.status == "failed",
                    SterilizationCycle.created_at >= now - timedelta(days=7),
                )
            )
            .order_by(SterilizationCycle.created_at.desc())
            .limit(5)
        )
        for cycle in failed_result.scalars().all():
            alerts.append(AlertItem(
                id=f"sterilization-failed-{cycle.id}",
                type="sterilization_failure",
                message=f"Cycle {cycle.batch_number} echoue",
                severity="critical",
                timestamp=cycle.created_at.isoformat(),
            ))

        recent_infections = await self.db.execute(
            select(InfectionCase)
            .where(InfectionCase.detection_date >= now - timedelta(days=7))
            .order_by(InfectionCase.detection_date.desc())
            .limit(5)
        )
        for case in recent_infections.scalars().all():
            alerts.append(AlertItem(
                id=f"infection-{case.id}",
                type="infection_detected",
                message=f"Infection {case.infection_type} detectee - Patient {case.patient_ipp}",
                severity="warning",
                timestamp=case.detection_date.isoformat(),
            ))

        return alerts
