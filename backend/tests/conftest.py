import asyncio
from typing import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.config.database import get_db
from app.core.security import create_access_token, get_password_hash
from app.main import app
from app.models.base import Base
from app.models.user_models import User

TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"

test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
test_session_factory = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(autouse=True)
async def setup_database():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    async with test_session_factory() as session:
        yield session


@pytest_asyncio.fixture
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def admin_user(db_session: AsyncSession) -> User:
    user = User(
        email="admin@sterileguard.test",
        name="Admin Test",
        hashed_password=get_password_hash("admin123"),
        role="admin",
        service="Administration",
    )
    db_session.add(user)
    await db_session.flush()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def admin_token(admin_user: User) -> str:
    token = create_access_token(data={"sub": str(admin_user.id), "role": admin_user.role})
    return token


@pytest_asyncio.fixture
async def tech_user(db_session: AsyncSession) -> User:
    user = User(
        email="tech@sterileguard.test",
        name="Technicien Test",
        hashed_password=get_password_hash("tech123"),
        role="technicien_sterilisation",
        service="Sterilisation Centrale",
    )
    db_session.add(user)
    await db_session.flush()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def tech_token(tech_user: User) -> str:
    token = create_access_token(data={"sub": str(tech_user.id), "role": tech_user.role})
    return token


@pytest_asyncio.fixture
async def hygienist_user(db_session: AsyncSession) -> User:
    user = User(
        email="hygienist@sterileguard.test",
        name="Medecin Hygieniste Test",
        hashed_password=get_password_hash("hyg123"),
        role="medecin_hygieniste",
        service="Hygiene Hospitaliere",
    )
    db_session.add(user)
    await db_session.flush()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def hygienist_token(hygienist_user: User) -> str:
    token = create_access_token(
        data={"sub": str(hygienist_user.id), "role": hygienist_user.role}
    )
    return token
