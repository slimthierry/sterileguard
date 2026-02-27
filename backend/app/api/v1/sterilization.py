from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.audit import create_audit_log
from app.core.dependencies import get_current_user, require_permission_dep
from app.models.user_models import User
from app.schemas.sterilization_schemas import (
    SterilizationCycleCreate,
    SterilizationCycleDetailResponse,
    SterilizationCycleListResponse,
    SterilizationCycleResponse,
    SterilizationCycleUpdate,
    SterilizationCycleValidate,
)
from app.services.sterilization_service import SterilizationService

router = APIRouter(prefix="/sterilization", tags=["Sterilisation"])


@router.get("/cycles", response_model=SterilizationCycleListResponse)
async def list_cycles(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    status: Optional[str] = None,
    autoclave_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("sterilization:read")),
):
    service = SterilizationService(db)
    return await service.list_cycles(
        skip=skip, limit=limit, status=status, autoclave_id=autoclave_id
    )


@router.get("/cycles/{cycle_id}", response_model=SterilizationCycleDetailResponse)
async def get_cycle(
    cycle_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("sterilization:read")),
):
    service = SterilizationService(db)
    return await service.get_cycle(cycle_id)


@router.post("/cycles", response_model=SterilizationCycleDetailResponse, status_code=201)
async def create_cycle(
    data: SterilizationCycleCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("sterilization:write")),
):
    service = SterilizationService(db)
    cycle = await service.create_cycle(data, operator_id=current_user.id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_sterilization_cycle",
        entity_type="sterilization_cycle",
        entity_id=cycle.id,
        details={
            "batch_number": cycle.batch_number,
            "cycle_type": cycle.cycle_type,
            "instrument_count": len(cycle.instrument_ids),
        },
    )

    return cycle


@router.put("/cycles/{cycle_id}/complete", response_model=SterilizationCycleResponse)
async def complete_cycle(
    cycle_id: int,
    data: SterilizationCycleUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("sterilization:write")),
):
    service = SterilizationService(db)
    cycle = await service.complete_cycle(cycle_id, data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="complete_sterilization_cycle",
        entity_type="sterilization_cycle",
        entity_id=cycle_id,
    )

    return cycle


@router.put("/cycles/{cycle_id}/validate", response_model=SterilizationCycleResponse)
async def validate_cycle(
    cycle_id: int,
    data: SterilizationCycleValidate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("sterilization:validate")),
):
    service = SterilizationService(db)
    cycle = await service.validate_cycle(cycle_id, data, validator_id=current_user.id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="validate_sterilization_cycle",
        entity_type="sterilization_cycle",
        entity_id=cycle_id,
        details={
            "biological_result": data.biological_indicator_result,
            "chemical_result": data.chemical_indicator_result,
            "final_status": cycle.status,
        },
    )

    return cycle
