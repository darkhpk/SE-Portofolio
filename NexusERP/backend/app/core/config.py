from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    # Application
    app_name: str = "NexusERP"
    app_version: str = "0.1.0"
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
