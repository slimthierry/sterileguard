from typing import Optional

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.exceptions import DuplicateException, NotFoundException
from app.models.department_models import Department
from app.models.infection_models import InfectionCase
from app.models.instrument_models import Instrument
from app.schemas.department_schemas import (
    DepartmentCreate,
    DepartmentListResponse,
    DepartmentResponse,
    DepartmentUpdate,
    DepartmentWithStatsResponse,
)


class DepartmentService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_department(self, data: DepartmentCreate) -> DepartmentResponse:
        existing = await self.db.execute(
            select(Department).where(Department.code == data.code)
        )
        if existing.scalar_one_or_none():
            raise DuplicateException("Department", "code", data.code)

        department = Department(**data.model_dump())
        self.db.add(department)
        await self.db.flush()
        await self.db.refresh(department)
        return DepartmentResponse.model_validate(department)

    async def get_department(self, department_id: int) -> DepartmentWithStatsResponse:
        result = await self.db.execute(
            select(Department).where(Department.id == department_id)
        )
        department = result.scalar_one_or_none()
        if not department:
            raise NotFoundException("Department", department_id)

        infection_count_result = await self.db.execute(
            select(func.count(InfectionCase.id)).where(
                InfectionCase.department_id == department_id
            )
        )
        infection_count = infection_count_result.scalar() or 0

        instrument_count_result = await self.db.execute(
            select(func.count(Instrument.id)).where(
                Instrument.department_id == department_id
            )
        )
        instrument_count = instrument_count_result.scalar() or 0

        dept_data = DepartmentResponse.model_validate(department).model_dump()
        return DepartmentWithStatsResponse(
            **dept_data,
            infection_count=infection_count,
            infection_rate=0.0,
            instrument_count=instrument_count,
        )

    async def list_departments(
        self, skip: int = 0, limit: int = 50
    ) -> DepartmentListResponse:
        count_result = await self.db.execute(select(func.count(Department.id)))
        total = count_result.scalar()

        result = await self.db.execute(
            select(Department).order_by(Department.name).offset(skip).limit(limit)
        )
        departments = result.scalars().all()

        return DepartmentListResponse(
            items=[DepartmentResponse.model_validate(d) for d in departments],
            total=total,
        )

    async def update_department(
        self, department_id: int, data: DepartmentUpdate
    ) -> DepartmentResponse:
        result = await self.db.execute(
            select(Department).where(Department.id == department_id)
        )
        department = result.scalar_one_or_none()
        if not department:
            raise NotFoundException("Department", department_id)

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(department, field, value)

        await self.db.flush()
        await self.db.refresh(department)
        return DepartmentResponse.model_validate(department)

    async def delete_department(self, department_id: int) -> None:
        result = await self.db.execute(
            select(Department).where(Department.id == department_id)
        )
        department = result.scalar_one_or_none()
        if not department:
            raise NotFoundException("Department", department_id)
        await self.db.delete(department)
