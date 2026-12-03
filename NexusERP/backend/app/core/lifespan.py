import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.database import close_database
from app.core.redis import close_redis

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("NexusERP application starting.")

    try:
        yield
    finally:
        logger.info("NexusERP application shutting down.")

        try:
            await close_redis()

        finally:
            await close_database()

        logger.info("Infrastructure resources released.")
