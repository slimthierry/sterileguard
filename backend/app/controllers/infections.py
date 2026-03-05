from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.audit import create_audit_log
from app.auth.dependencies import get_current_user, require_permission_dep
from app.models.user_models import User
from app.schemas.infection_schemas import (
    InfectionCaseCreate,
    InfectionCaseListResponse,
    InfectionCaseResponse,
    InfectionCaseUpdate,
)
from app.services.infection_service import InfectionService

router = APIRouter(prefix="/infections", tags=["Infections"])


@router.get("", response_model=InfectionCaseListResponse)
async def list_infections(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    department_id: Optional[int] = None,
    infection_type: Optional[str] = None,
    status: Optional[str] = None,
    source: Optional[str] = None,
    patient_ipp: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("infections:read")),
):
    service = InfectionService(db)
    return await service.list_cases(
        skip=skip,
        limit=limit,
        department_id=department_id,
        infection_type=infection_type,
        status=status,
        source=source,
        patient_ipp=patient_ipp,
    )


@router.get("/{case_id}", response_model=InfectionCaseResponse)
async def get_infection(
    case_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("infections:read")),
):
    service = InfectionService(db)
    return await service.get_case(case_id)


@router.post("", response_model=InfectionCaseResponse, status_code=201)
async def create_infection(
    data: InfectionCaseCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("infections:write")),
):
    service = InfectionService(db)
    case = await service.create_case(data, reported_by=current_user.id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_infection_case",
        entity_type="infection_case",
        entity_id=case.id,
        details={
            "patient_ipp": case.patient_ipp,
            "infection_type": case.infection_type,
            "department_id": case.department_id,
        },
    )

    return case


@router.put("/{case_id}", response_model=InfectionCaseResponse)
async def update_infection(
    case_id: int,
    data: InfectionCaseUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("infections:write")),
):
    service = InfectionService(db)
    case = await service.update_case(case_id, data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="update_infection_case",
        entity_type="infection_case",
        entity_id=case_id,
        details=data.model_dump(exclude_unset=True),
    )

    return case


@router.delete("/{case_id}", status_code=204)
async def delete_infection(
    case_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("infections:delete")),
):
    service = InfectionService(db)
    await service.delete_case(case_id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="delete_infection_case",
        entity_type="infection_case",
        entity_id=case_id,
    )
