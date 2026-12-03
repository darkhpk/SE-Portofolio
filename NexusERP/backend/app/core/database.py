from collections.abc import AsyncIterator

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings

# Create the asynchronous database engine.
engine = create_async_engine(
    settings.database_url,
    pool_size=settings.db_pool_size,
    max_overflow=settings.db_max_overflow,
    pool_timeout=settings.db_pool_timeout,
    pool_recycle=settings.db_pool_recycle,
    pool_pre_ping=True,
    connect_args={"connect_timeout": settings.db_connect_timeout},
    echo=False,
)

# Create a factory for database sessions.
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_db() -> AsyncIterator[AsyncSession]:
    """
    Provide a database session for one request.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session

        except Exception:
            await session.rollback()
            raise


async def check_database_connection() -> bool:
    """
    Varify that PostgreSQL accepts SQL queries.
    """
    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))

        return result.scalar_one() == 1


async def close_database() -> None:
    """
    Dispose of the database connection pool.
    """
    await engine.dispose()
