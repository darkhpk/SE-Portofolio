from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    # Application
    app_name: str = "NexusERP"
    app_version: str = "0.1.1"
    app_env: str = "development"
    debug: bool = False

    # API
    api_v1_prefix: str = "/api/v1"

    # Frontend
    cors_origins: list[str] = ["http://localhost:5173"]

    # PostgreSQL
    database_url: str

    # Redis
    redis_url: str

    # Database connection pool
    db_pool_size: int = Field(default=5, ge=1)
    db_max_overflow: int = Field(default=10, ge=0)
    db_pool_timeout: int = Field(default=10, ge=1)
    db_pool_recycle: int = Field(default=1800, ge=1)
    db_connect_timeout: int = Field(default=5, ge=1)

    # Redis connection pool
    redis_max_connections: int = Field(default=20, ge=1)
    redis_socket_timeout: float = Field(default=3, gt=0)

    # Infrastructure
    health_check_timeout: float = Field(default=3, gt=0)

    # Integration testing
    test_database_url: str | None = None
    test_redis_url: str | None = None

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
