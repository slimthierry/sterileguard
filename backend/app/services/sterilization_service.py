from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import (
    NotFoundException,
    SterilizationException,
    ValidationException,
)
from app.models.instrument_models import Instrument
from app.models.sterilization_models import SterilizationCycle, SterilizationCycleInstrument
from app.schemas.sterilization_schemas import (
    SterilizationCycleCreate,
    SterilizationCycleDetailResponse,
    SterilizationCycleListResponse,
    SterilizationCycleResponse,
    SterilizationCycleUpdate,
    SterilizationCycleValidate,
)
from app.services.webhook_service import WebhookService


class SterilizationService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_cycle(
        self, data: SterilizationCycleCreate, operator_id: int
    ) -> SterilizationCycleDetailResponse:
        for instrument_id in data.instrument_ids:
            result = await self.db.execute(
                select(Instrument).where(Instrument.id == instrument_id)
            )
            instrument = result.scalar_one_or_none()
            if not instrument:
                raise NotFoundException("Instrument", instrument_id)
            if instrument.status == "retired":
                raise SterilizationException(
                    f"L'instrument '{instrument.code}' est retiré du service."
                )

        cycle = SterilizationCycle(
            batch_number=data.batch_number,
            autoclave_id=data.autoclave_id,
            cycle_type=data.cycle_type,
            temperature_celsius=data.temperature_celsius,
            pressure_bar=data.pressure_bar,
            duration_minutes=data.duration_minutes,
            operator_id=operator_id,
            started_at=data.started_at,
            status="in_progress",
        )
        self.db.add(cycle)
        await self.db.flush()

        for instrument_id in data.instrument_ids:
            link = SterilizationCycleInstrument(
                cycle_id=cycle.id,
                instrument_id=instrument_id,
            )
            self.db.add(link)

            result = await self.db.execute(
                select(Instrument).where(Instrument.id == instrument_id)
            )
            instrument = result.scalar_one_or_none()
            if instrument:
                instrument.status = "in_sterilization"

        await self.db.flush()
        await self.db.refresh(cycle)

        return SterilizationCycleDetailResponse(
            **SterilizationCycleResponse.model_validate(cycle).model_dump(),
            instrument_ids=data.instrument_ids,
        )

    async def get_cycle(self, cycle_id: int) -> SterilizationCycleDetailResponse:
        result = await self.db.execute(
            select(SterilizationCycle).where(SterilizationCycle.id == cycle_id)
        )
        cycle = result.scalar_one_or_none()
        if not cycle:
            raise NotFoundException("SterilizationCycle", cycle_id)

        links_result = await self.db.execute(
            select(SterilizationCycleInstrument.instrument_id).where(
                SterilizationCycleInstrument.cycle_id == cycle_id
            )
        )
        instrument_ids = [row[0] for row in links_result.all()]

        return SterilizationCycleDetailResponse(
            **SterilizationCycleResponse.model_validate(cycle).model_dump(),
            instrument_ids=instrument_ids,
        )

    async def list_cycles(
        self,
        skip: int = 0,
        limit: int = 50,
        status: Optional[str] = None,
        autoclave_id: Optional[int] = None,
    ) -> SterilizationCycleListResponse:
        query = select(SterilizationCycle)
        count_query = select(func.count(SterilizationCycle.id))

        if status:
            query = query.where(SterilizationCycle.status == status)
            count_query = count_query.where(SterilizationCycle.status == status)
        if autoclave_id:
            query = query.where(SterilizationCycle.autoclave_id == autoclave_id)
            count_query = count_query.where(SterilizationCycle.autoclave_id == autoclave_id)

        total_result = await self.db.execute(count_query)
        total = total_result.scalar()

        result = await self.db.execute(
            query.order_by(SterilizationCycle.started_at.desc()).offset(skip).limit(limit)
        )
        cycles = result.scalars().all()

        return SterilizationCycleListResponse(
            items=[SterilizationCycleResponse.model_validate(c) for c in cycles],
            total=total,
        )

    async def complete_cycle(
        self, cycle_id: int, data: SterilizationCycleUpdate
    ) -> SterilizationCycleResponse:
        result = await self.db.execute(
            select(SterilizationCycle).where(SterilizationCycle.id == cycle_id)
        )
        cycle = result.scalar_one_or_none()
        if not cycle:
            raise NotFoundException("SterilizationCycle", cycle_id)

        if cycle.status != "in_progress":
            raise SterilizationException("Seul un cycle en cours peut être complété.")

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(cycle, field, value)

        if not cycle.completed_at:
            cycle.completed_at = datetime.now(timezone.utc)
        cycle.status = "completed"

        await self.db.flush()
        await self.db.refresh(cycle)
        return SterilizationCycleResponse.model_validate(cycle)

    async def validate_cycle(
        self, cycle_id: int, data: SterilizationCycleValidate, validator_id: int
    ) -> SterilizationCycleResponse:
        result = await self.db.execute(
            select(SterilizationCycle).where(SterilizationCycle.id == cycle_id)
        )
        cycle = result.scalar_one_or_none()
        if not cycle:
            raise NotFoundException("SterilizationCycle", cycle_id)

        if cycle.status != "completed":
            raise SterilizationException("Seul un cycle complété peut être validé.")

        cycle.biological_indicator_result = data.biological_indicator_result
        cycle.chemical_indicator_result = data.chemical_indicator_result
        cycle.validated_by = validator_id
        cycle.validated_at = datetime.now(timezone.utc)

        if data.biological_indicator_result == "passed" and data.chemical_indicator_result == "passed":
            cycle.status = "validated"

            links_result = await self.db.execute(
                select(SterilizationCycleInstrument.instrument_id).where(
                    SterilizationCycleInstrument.cycle_id == cycle_id
                )
            )
            for row in links_result.all():
                instr_result = await self.db.execute(
                    select(Instrument).where(Instrument.id == row[0])
                )
                instrument = instr_result.scalar_one_or_none()
                if instrument:
                    instrument.status = "available"
                    instrument.sterilization_cycle_count += 1
                    instrument.last_sterilization_date = datetime.now(timezone.utc)
        else:
            cycle.status = "failed"
            webhook_service = WebhookService()
            await webhook_service.send_event(
                "sterilization_failure",
                {
                    "cycle_id": cycle.id,
                    "batch_number": cycle.batch_number,
                    "biological": data.biological_indicator_result,
                    "chemical": data.chemical_indicator_result,
                },
            )

        await self.db.flush()
        await self.db.refresh(cycle)
        return SterilizationCycleResponse.model_validate(cycle)
