from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "SterileGuard"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str = "postgresql+asyncpg://sterileguard:sterileguard_secret@localhost:5432/sterileguard"
    DATABASE_URL_SYNC: str = "postgresql://sterileguard:sterileguard_secret@localhost:5432/sterileguard"

    REDIS_URL: str = "redis://localhost:6379/0"

    SECRET_KEY: str = "sterileguard-dev-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480

    CORS_ORIGINS: list[str] = [
        "http://localhost:3800",
        "http://127.0.0.1:3800",
    ]

    WEBHOOK_SECRET: Optional[str] = None
    WEBHOOK_URLS: list[str] = []

    NATIONAL_BENCHMARK_INFECTION_RATE: float = 5.0

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
