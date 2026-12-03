import uuid, sys, asyncio
from collections.abc import AsyncIterator

import pytest
import pytest_asyncio
from redis.asyncio import Redis
from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.pool import NullPool

from app.core.cache import CacheService
from app.core.config import settings

@pytest.fixture(scope="session")
async def db_session() -> AsyncIterator[AsyncSession]:
    if not settings.test_database_url:
        pytest.fail("TEST_DATABASE_URL is not configured.")

    url = make_url(settings.test_database_url)

    # Prevent tests from targeting our normal database.
    if url.database != "nexuserp_test":
        pytest.fail("Integration test require nexuserp_test.")

    engine = create_async_engine(settings.test_database_url, poolclass=NullPool)

    try:
        async with engine.connect() as connection:
            database_name = await connection.scalar(text("SELECT current_database()"))

            if database_name != "nexuserp_test":
                pytest.fail("Unexpected test database.")

            # Finish the transaction started by SELECT.
            await connection.rollback()

            transaction = await connection.begin()

            try:
                async with AsyncSession(
                    bind=connection,
                    expire_on_commit=False,
                    join_transaction_mode=("create_savepoint"),
                ) as session:
                    yield session
            finally:
                if transaction.is_active:
                    await transaction.rollback()
    finally:
        await engine.dispose()


@pytest_asyncio.fixture
async def test_cache() -> AsyncIterator[CacheService]:
    if not settings.test_redis_url:
        pytest.fail("TEST_REDIS_URL is not configured.")

    client = Redis.from_url(settings.test_redis_url, decode_responses=True)
    namespace = f"nexuserp:test:{uuid.uuid4()}"

    try:
        if client.connection_pool.connection_kwargs.get("db") != 15:
            pytest.fail("Tests require Redis database 15.")

        await client.ping()

        yield CacheService(client=client, namespace=namespace)
    finally:
        try:
            async for key in client.scan_iter(match=f"{namespace}:*"):
                await client.delete(key)
        finally:
            await client.aclose()
