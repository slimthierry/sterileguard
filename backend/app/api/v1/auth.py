from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.audit import create_audit_log
from app.core.dependencies import get_current_user, require_permission_dep
from app.models.user_models import User
from app.schemas.auth_schemas import LoginRequest, LoginResponse
from app.schemas.user_schemas import UserCreate, UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentification"])


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    service = AuthService(db)
    response = await service.login(request)

    await create_audit_log(
        db=db,
        user_id=response.user_id,
        action="login",
        entity_type="user",
        entity_id=response.user_id,
        details={"email": response.email},
    )

    return response


@router.post("/register", response_model=UserResponse)
async def register(
    request: UserCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission_dep("users:write")),
):
    service = AuthService(db)
    user = await service.register(request)

    await create_audit_log(
        db=db,
        user_id=current_user.id,
        action="create_user",
        entity_type="user",
        entity_id=user.id,
        details={"email": user.email, "role": user.role},
    )

    return user


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)
