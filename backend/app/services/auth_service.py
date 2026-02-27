from datetime import timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.settings import settings
from app.core.exceptions import NotFoundException, SterileGuardException
from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user_models import User
from app.schemas.auth_schemas import LoginRequest, LoginResponse
from app.schemas.user_schemas import UserCreate, UserResponse


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def login(self, request: LoginRequest) -> LoginResponse:
        result = await self.db.execute(
            select(User).where(User.email == request.email)
        )
        user = result.scalar_one_or_none()

        if not user or not verify_password(request.password, user.hashed_password):
            raise SterileGuardException(
                detail="Email ou mot de passe incorrect",
                status_code=401,
            )

        access_token = create_access_token(
            data={"sub": str(user.id), "role": user.role},
            expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return LoginResponse(
            access_token=access_token,
            user_id=user.id,
            email=user.email,
            name=user.name,
            role=user.role,
        )

    async def register(self, request: UserCreate) -> UserResponse:
        existing = await self.db.execute(
            select(User).where(User.email == request.email)
        )
        if existing.scalar_one_or_none():
            raise SterileGuardException(
                detail=f"L'email '{request.email}' est déjà utilisé",
                status_code=409,
            )

        user = User(
            email=request.email,
            name=request.name,
            hashed_password=get_password_hash(request.password),
            role=request.role,
            service=request.service,
        )
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)

        return UserResponse.model_validate(user)
