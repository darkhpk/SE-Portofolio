import asyncio
import logging
from collections.abc import Awaitable, Callable
from datetime import datetime, timezone
from time import perf_counter
from typing import Literal

from fastapi import APIRouter, Response, status
from pydantic import BaseModel

from app.core.config import settings
from app.core.database import check_database_connection
from app.core.redis import check_redis_connection

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health", tags=["Health"])


class HealthResponse(BaseModel):
    status: str
    application: str
    version: str
    environment: str
    timestamp: datetime


class DependencyHealth(BaseModel):
    status: Literal["healthy", "unavailable"]
    latency_ms: float


class ReadinessResponse(BaseModel):
    status: Literal["ready", "not_ready"]
    application: str
    dependencies: dict[str, DependencyHealth]
    timestamp: datetime


async def check_dependency(
    name: str, check: Callable[[], Awaitable[bool]]
) -> DependencyHealth:
    start = perf_counter()

    try:
        result = await asyncio.wait_for(check(), timeout=settings.health_check_timeout)

        dependency_status = "healthy" if result else "unavailable"
    except Exception as exc:
        logger.warning("Health check failed for %s: %s", name, type(exc).__name__)

        dependency_status = "unavailable"

    latency = (perf_counter() - start) * 1000

    return DependencyHealth(status=dependency_status, latency_ms=round(latency, 2))


@router.get("", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    return HealthResponse(
        status="healthy",
        application=settings.app_name,
        version=settings.app_version,
        environment=settings.app_env,
        timestamp=datetime.now(timezone.utc),
    )


@router.get(
    "/ready",
    response_model=ReadinessResponse,
    responses={
        503: {"model": ReadinessResponse, "description": "Dependency unavailable"}
    },
)
async def readiness_check(response: Response) -> ReadinessResponse:
    database_health, redis_health = await asyncio.gather(
        check_dependency("database", check_database_connection),
        check_dependency("redis", check_redis_connection),
    )

    dependencies = {"database": database_health, "redis": redis_health}

    is_ready = all(
        dependency.status == "healthy" for dependency in dependencies.values()
    )

    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return ReadinessResponse(
        status=("ready" if is_ready else "not_ready"),
        application=settings.app_name,
        dependencies=dependencies,
        timestamp=datetime.now(timezone.utc),
    )
