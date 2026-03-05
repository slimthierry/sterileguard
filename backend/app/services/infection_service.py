from typing import Optional

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.exceptions import NotFoundException
from app.models.infection_models import InfectionCase
from app.schemas.infection_schemas import (
    InfectionCaseCreate,
    InfectionCaseListResponse,
    InfectionCaseResponse,
    InfectionCaseUpdate,
)
from app.services.webhook_service import WebhookService


class InfectionService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_case(
        self, data: InfectionCaseCreate, reported_by: int
    ) -> InfectionCaseResponse:
        case = InfectionCase(
            **data.model_dump(),
            reported_by=reported_by,
            status="suspected",
        )
        self.db.add(case)
        await self.db.flush()
        await self.db.refresh(case)

        webhook_service = WebhookService()
        await webhook_service.send_event(
            "infection_detected",
            {
                "case_id": case.id,
                "patient_ipp": case.patient_ipp,
                "infection_type": case.infection_type,
                "department_id": case.department_id,
                "source": case.source,
            },
        )

        return InfectionCaseResponse.model_validate(case)

    async def get_case(self, case_id: int) -> InfectionCaseResponse:
        result = await self.db.execute(
            select(InfectionCase).where(InfectionCase.id == case_id)
        )
        case = result.scalar_one_or_none()
        if not case:
            raise NotFoundException("InfectionCase", case_id)
        return InfectionCaseResponse.model_validate(case)

    async def list_cases(
        self,
        skip: int = 0,
        limit: int = 50,
        department_id: Optional[int] = None,
        infection_type: Optional[str] = None,
        status: Optional[str] = None,
        source: Optional[str] = None,
        patient_ipp: Optional[str] = None,
    ) -> InfectionCaseListResponse:
        query = select(InfectionCase)
        count_query = select(func.count(InfectionCase.id))

        if department_id:
            query = query.where(InfectionCase.department_id == department_id)
            count_query = count_query.where(InfectionCase.department_id == department_id)
        if infection_type:
            query = query.where(InfectionCase.infection_type == infection_type)
            count_query = count_query.where(InfectionCase.infection_type == infection_type)
        if status:
            query = query.where(InfectionCase.status == status)
            count_query = count_query.where(InfectionCase.status == status)
        if source:
            query = query.where(InfectionCase.source == source)
            count_query = count_query.where(InfectionCase.source == source)
        if patient_ipp:
            query = query.where(InfectionCase.patient_ipp == patient_ipp)
            count_query = count_query.where(InfectionCase.patient_ipp == patient_ipp)

        total_result = await self.db.execute(count_query)
        total = total_result.scalar()

        result = await self.db.execute(
            query.order_by(InfectionCase.detection_date.desc()).offset(skip).limit(limit)
        )
        cases = result.scalars().all()

        return InfectionCaseListResponse(
            items=[InfectionCaseResponse.model_validate(c) for c in cases],
            total=total,
        )

    async def update_case(
        self, case_id: int, data: InfectionCaseUpdate
    ) -> InfectionCaseResponse:
        result = await self.db.execute(
            select(InfectionCase).where(InfectionCase.id == case_id)
        )
        case = result.scalar_one_or_none()
        if not case:
            raise NotFoundException("InfectionCase", case_id)

        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(case, field, value)

        await self.db.flush()
        await self.db.refresh(case)
        return InfectionCaseResponse.model_validate(case)

    async def delete_case(self, case_id: int) -> None:
        result = await self.db.execute(
            select(InfectionCase).where(InfectionCase.id == case_id)
        )
        case = result.scalar_one_or_none()
        if not case:
            raise NotFoundException("InfectionCase", case_id)
        await self.db.delete(case)
