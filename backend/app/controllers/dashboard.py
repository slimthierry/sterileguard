from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.dependencies import require_permission_dep
from app.models.user_models import User
from app.schemas.dashboard_schemas import DashboardData
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["Tableau de bord"])


@router.get("", response_model=DashboardData)
async def get_dashboard(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("dashboard:read")),
):
    service = DashboardService(db)
    return await service.get_dashboard()
