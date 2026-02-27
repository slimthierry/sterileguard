from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.audit import create_audit_log
from app.core.dependencies import get_current_user, require_permission_dep
from app.models.user_models import User
from app.schemas.department_schemas import (
    DepartmentCreate,
    DepartmentListResponse,
    DepartmentResponse,
    DepartmentUpdate,
    DepartmentWithStatsResponse,
)
from app.services.department_service import DepartmentService

router = APIRouter(prefix="/departments", tags=["Departements"])


@router.get("", response_model=DepartmentListResponse)
async def list_departments(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("departments:read")),
):
    service = DepartmentService(db)
    return await service.list_departments(skip=skip, limit=limit)


@router.get("/{department_id}", response_model=DepartmentWithStatsResponse)
async def get_department(
    department_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("departments:read")),
):
    service = DepartmentService(db)
    return await service.get_department(department_id)


@router.post("", response_model=DepartmentResponse, status_code=201)
async def create_department(
    data: DepartmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("departments:write")),
):
    service = DepartmentService(db)
    department = await service.create_department(data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_department",
        entity_type="department",
        entity_id=department.id,
        details={"name": department.name, "code": department.code},
    )

    return department


@router.put("/{department_id}", response_model=DepartmentResponse)
async def update_department(
    department_id: int,
    data: DepartmentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("departments:write")),
):
    service = DepartmentService(db)
    department = await service.update_department(department_id, data)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="update_department",
        entity_type="department",
        entity_id=department_id,
        details=data.model_dump(exclude_unset=True),
    )

    return department


@router.delete("/{department_id}", status_code=204)
async def delete_department(
    department_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("departments:write")),
):
    service = DepartmentService(db)
    await service.delete_department(department_id)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="delete_department",
        entity_type="department",
        entity_id=department_id,
    )
