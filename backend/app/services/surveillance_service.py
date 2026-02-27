from datetime import datetime, timedelta, timezone
from typing import Optional

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.settings import settings
from app.models.department_models import Department
from app.models.infection_models import InfectionCase
from app.schemas.surveillance_schemas import (
    DepartmentHeatmapData,
    InfectionRateByDepartment,
    InfectionRateByOrganism,
    InfectionRateByType,
    InfectionTrend,
    SurveillanceDashboard,
)
from app.utils.infection_rates import calculate_infection_rate


class SurveillanceService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_surveillance_dashboard(
        self,
        period_start: Optional[datetime] = None,
        period_end: Optional[datetime] = None,
    ) -> SurveillanceDashboard:
        if not period_end:
            period_end = datetime.now(timezone.utc)
        if not period_start:
            period_start = period_end - timedelta(days=30)

        rates_by_department = await self._get_rates_by_department(period_start, period_end)
        rates_by_type = await self._get_rates_by_type(period_start, period_end)
        rates_by_organism = await self._get_rates_by_organism(period_start, period_end)
        trends = await self._get_trends(period_start, period_end)
        heatmap = await self._get_heatmap(period_start, period_end)

        total_result = await self.db.execute(
            select(func.count(InfectionCase.id)).where(
                and_(
                    InfectionCase.detection_date >= period_start,
                    InfectionCase.detection_date <= period_end,
                )
            )
        )
        total_infections = total_result.scalar() or 0

        nosocomial_result = await self.db.execute(
            select(func.count(InfectionCase.id)).where(
                and_(
                    InfectionCase.detection_date >= period_start,
                    InfectionCase.detection_date <= period_end,
                    InfectionCase.source == "nosocomial",
                )
            )
        )
        nosocomial_count = nosocomial_result.scalar() or 0
        nosocomial_pct = (nosocomial_count / total_infections * 100) if total_infections > 0 else 0.0

        return SurveillanceDashboard(
            rates_by_department=rates_by_department,
            rates_by_type=rates_by_type,
            rates_by_organism=rates_by_organism,
            trends=trends,
            heatmap=heatmap,
            total_infections=total_infections,
            nosocomial_percentage=round(nosocomial_pct, 1),
            period_start=period_start,
            period_end=period_end,
        )

    async def _get_rates_by_department(
        self, period_start: datetime, period_end: datetime
    ) -> list[InfectionRateByDepartment]:
        departments_result = await self.db.execute(select(Department))
        departments = departments_result.scalars().all()

        results = []
        days = (period_end - period_start).days or 1

        for dept in departments:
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

            results.append(InfectionRateByDepartment(
                department_id=dept.id,
                department_name=dept.name,
                infection_count=infection_count,
                patient_days=patient_days,
                rate_per_1000=rate,
                benchmark=settings.NATIONAL_BENCHMARK_INFECTION_RATE,
            ))

        return results

    async def _get_rates_by_type(
        self, period_start: datetime, period_end: datetime
    ) -> list[InfectionRateByType]:
        result = await self.db.execute(
            select(
                InfectionCase.infection_type,
                func.count(InfectionCase.id).label("count"),
            )
            .where(
                and_(
                    InfectionCase.detection_date >= period_start,
                    InfectionCase.detection_date <= period_end,
                )
            )
            .group_by(InfectionCase.infection_type)
        )
        rows = result.all()
        total = sum(r.count for r in rows) or 1

        return [
            InfectionRateByType(
                infection_type=r.infection_type,
                count=r.count,
                percentage=round(r.count / total * 100, 1),
            )
            for r in rows
        ]

    async def _get_rates_by_organism(
        self, period_start: datetime, period_end: datetime
    ) -> list[InfectionRateByOrganism]:
        result = await self.db.execute(
            select(
                InfectionCase.organism,
                func.count(InfectionCase.id).label("count"),
            )
            .where(
                and_(
                    InfectionCase.detection_date >= period_start,
                    InfectionCase.detection_date <= period_end,
                    InfectionCase.organism.isnot(None),
                )
            )
            .group_by(InfectionCase.organism)
        )
        rows = result.all()
        total = sum(r.count for r in rows) or 1

        return [
            InfectionRateByOrganism(
                organism=r.organism,
                count=r.count,
                percentage=round(r.count / total * 100, 1),
            )
            for r in rows
        ]

    async def _get_trends(
        self, period_start: datetime, period_end: datetime
    ) -> list[InfectionTrend]:
        trends = []
        current = period_start
        while current < period_end:
            week_end = min(current + timedelta(days=7), period_end)
            result = await self.db.execute(
                select(func.count(InfectionCase.id)).where(
                    and_(
                        InfectionCase.detection_date >= current,
                        InfectionCase.detection_date < week_end,
                    )
                )
            )
            count = result.scalar() or 0
            trends.append(InfectionTrend(
                period=current.strftime("%Y-%m-%d"),
                infection_count=count,
                rate_per_1000=0.0,
            ))
            current = week_end

        return trends

    async def _get_heatmap(
        self, period_start: datetime, period_end: datetime
    ) -> list[DepartmentHeatmapData]:
        result = await self.db.execute(
            select(
                InfectionCase.department_id,
                InfectionCase.infection_type,
                func.count(InfectionCase.id).label("count"),
            )
            .where(
                and_(
                    InfectionCase.detection_date >= period_start,
                    InfectionCase.detection_date <= period_end,
                )
            )
            .group_by(InfectionCase.department_id, InfectionCase.infection_type)
        )
        rows = result.all()

        heatmap = []
        for r in rows:
            dept_result = await self.db.execute(
                select(Department.name).where(Department.id == r.department_id)
            )
            dept_name = dept_result.scalar() or "Unknown"

            severity = "low" if r.count < 3 else "medium" if r.count < 7 else "high"
            heatmap.append(DepartmentHeatmapData(
                department_id=r.department_id,
                department_name=dept_name,
                infection_type=r.infection_type,
                count=r.count,
                severity=severity,
            ))

        return heatmap
