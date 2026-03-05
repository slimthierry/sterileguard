from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.dependencies import require_permission_dep
from app.models.user_models import User
from app.schemas.surveillance_schemas import SurveillanceDashboard
from app.services.surveillance_service import SurveillanceService

router = APIRouter(prefix="/surveillance", tags=["Surveillance"])


@router.get("/dashboard", response_model=SurveillanceDashboard)
async def get_surveillance_dashboard(
    period_start: Optional[datetime] = None,
    period_end: Optional[datetime] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("surveillance:read")),
):
    service = SurveillanceService(db)
    return await service.get_surveillance_dashboard(
        period_start=period_start,
        period_end=period_end,
    )
