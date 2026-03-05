from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.audit import create_audit_log
from app.auth.dependencies import get_current_user, require_permission_dep
from app.models.user_models import User
from app.schemas.instrument_schemas import (
    AutoclaveCreate,
    AutoclaveResponse,
    InstrumentCreate,
    InstrumentListResponse,
    InstrumentResponse,
    InstrumentUpdate,
)
from app.services.instrument_service import InstrumentService

router = APIRouter(prefix="/instruments", tags=["Instruments"])


@router.get("", response_model=InstrumentListResponse)
async def list_instruments(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    status: Optional[str] = None,
    type: Optional[str] = None,
    department_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:read")),
):
    service = InstrumentService(db)
    return await service.list_instruments(
        skip=skip, limit=limit, status=status, type=type, department_id=department_id
    )


@router.get("/{instrument_id}", response_model=InstrumentResponse)
async def get_instrument(
    instrument_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:read")),
):
    service = InstrumentService(db)
    return await service.get_instrument(instrument_id)


@router.post("", response_model=InstrumentResponse, status_code=201)
async def create_instrument(
    data: InstrumentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:write")),
):
    service = InstrumentService(db)
    instrument = await service.create_instrument(data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_instrument",
        entity_type="instrument",
        entity_id=instrument.id,
        details={"code": instrument.code, "name": instrument.name},
    )

    return instrument


@router.put("/{instrument_id}", response_model=InstrumentResponse)
async def update_instrument(
    instrument_id: int,
    data: InstrumentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:write")),
):
    service = InstrumentService(db)
    instrument = await service.update_instrument(instrument_id, data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="update_instrument",
        entity_type="instrument",
        entity_id=instrument_id,
        details=data.model_dump(exclude_unset=True),
    )

    return instrument


@router.delete("/{instrument_id}", status_code=204)
async def delete_instrument(
    instrument_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:write")),
):
    service = InstrumentService(db)
    await service.delete_instrument(instrument_id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="delete_instrument",
        entity_type="instrument",
        entity_id=instrument_id,
    )


@router.get("/autoclaves/list", response_model=list[AutoclaveResponse])
async def list_autoclaves(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:read")),
):
    service = InstrumentService(db)
    return await service.list_autoclaves()


@router.post("/autoclaves", response_model=AutoclaveResponse, status_code=201)
async def create_autoclave(
    data: AutoclaveCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("instruments:write")),
):
    service = InstrumentService(db)
    autoclave = await service.create_autoclave(data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_autoclave",
        entity_type="autoclave",
        entity_id=autoclave.id,
        details={"name": autoclave.name, "serial_number": autoclave.serial_number},
    )

    return autoclave
