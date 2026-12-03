from redis.asyncio import Redis

from app.core.config import settings

redis_client: Redis = Redis.from_url(
    settings.redis_url,
    encoding="utf-8",
    decode_responses=True,
    max_connections=settings.redis_max_connections,
    socket_connect_timeout=settings.redis_socket_timeout,
    socket_timeout=settings.redis_socket_timeout,
    health_check_interval=30,
)


def get_redis() -> Redis:
    """
    Return the shared Redis client.
    """
    return redis_client


async def check_redis_connection() -> bool:
    """
    Verify that Redis responds to PING.
    """
    return bool(await redis_client.ping())


async def close_redis() -> None:
    """
    Close Redis connections and release resources.
    """
    await redis_client.aclose()
