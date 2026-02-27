from typing import Optional

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import DuplicateException, NotFoundException
from app.models.instrument_models import Instrument, Autoclave
from app.schemas.instrument_schemas import (
    AutoclaveCreate,
    AutoclaveResponse,
    AutoclaveUpdate,
    InstrumentCreate,
    InstrumentListResponse,
    InstrumentResponse,
    InstrumentUpdate,
)


class InstrumentService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_instrument(self, data: InstrumentCreate) -> InstrumentResponse:
        existing = await self.db.execute(
            select(Instrument).where(Instrument.code == data.code)
        )
        if existing.scalar_one_or_none():
            raise DuplicateException("Instrument", "code", data.code)

        instrument = Instrument(**data.model_dump())
        self.db.add(instrument)
        await self.db.flush()
        await self.db.refresh(instrument)
        return InstrumentResponse.model_validate(instrument)

    async def get_instrument(self, instrument_id: int) -> InstrumentResponse:
        result = await self.db.execute(
            select(Instrument).where(Instrument.id == instrument_id)
        )
        instrument = result.scalar_one_or_none()
        if not instrument:
            raise NotFoundException("Instrument", instrument_id)
        return InstrumentResponse.model_validate(instrument)

    async def list_instruments(
        self,
        skip: int = 0,
        limit: int = 50,
        status: Optional[str] = None,
        type: Optional[str] = None,
        department_id: Optional[int] = None,
    ) -> InstrumentListResponse:
        query = select(Instrument)
        count_query = select(func.count(Instrument.id))

        if status:
            query = query.where(Instrument.status == status)
            count_query = count_query.where(Instrument.status == status)
        if type:
            query = query.where(Instrument.type == type)
            count_query = count_query.where(Instrument.type == type)
        if department_id:
            query = query.where(Instrument.department_id == department_id)
            count_query = count_query.where(Instrument.department_id == department_id)

        total_result = await self.db.execute(count_query)
        total = total_result.scalar()

        result = await self.db.execute(
            query.order_by(Instrument.created_at.desc()).offset(skip).limit(limit)
        )
        instruments = result.scalars().all()

        return InstrumentListResponse(
            items=[InstrumentResponse.model_validate(i) for i in instruments],
            total=total,
        )

    async def update_instrument(
        self, instrument_id: int, data: InstrumentUpdate
    ) -> InstrumentResponse:
        result = await self.db.execute(
            select(Instrument).where(Instrument.id == instrument_id)
        )
        instrument = result.scalar_one_or_none()
        if not instrument:
            raise NotFoundException("Instrument", instrument_id)

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(instrument, field, value)

        await self.db.flush()
        await self.db.refresh(instrument)
        return InstrumentResponse.model_validate(instrument)

    async def delete_instrument(self, instrument_id: int) -> None:
        result = await self.db.execute(
            select(Instrument).where(Instrument.id == instrument_id)
        )
        instrument = result.scalar_one_or_none()
        if not instrument:
            raise NotFoundException("Instrument", instrument_id)
        await self.db.delete(instrument)

    async def create_autoclave(self, data: AutoclaveCreate) -> AutoclaveResponse:
        existing = await self.db.execute(
            select(Autoclave).where(Autoclave.serial_number == data.serial_number)
        )
        if existing.scalar_one_or_none():
            raise DuplicateException("Autoclave", "serial_number", data.serial_number)

        autoclave = Autoclave(**data.model_dump())
        self.db.add(autoclave)
        await self.db.flush()
        await self.db.refresh(autoclave)
        return AutoclaveResponse.model_validate(autoclave)

    async def list_autoclaves(self) -> list[AutoclaveResponse]:
        result = await self.db.execute(
            select(Autoclave).order_by(Autoclave.name)
        )
        autoclaves = result.scalars().all()
        return [AutoclaveResponse.model_validate(a) for a in autoclaves]
