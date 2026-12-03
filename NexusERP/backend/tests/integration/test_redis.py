import asyncio

import pytest

from app.core.cache import CacheService

pytestmark = pytest.mark.integration


async def test_cache_set_and_get(test_cache: CacheService):
    value = {"application": "NexusERP", "version": "0.1.1"}

    await test_cache.set("application", value)

    result = await test_cache.get("application")

    assert result == value


async def test_cache_missing_key(test_cache: CacheService):
    result = await test_cache.get("missing")

    assert result is None


async def test_cache_exists(test_cache: CacheService):
    await test_cache.set("exists", True)

    assert await test_cache.exists("exists")


async def test_cache_delete(test_cache: CacheService):
    await test_cache.set("delete", "test")

    deleted = await test_cache.delete("delete")

    assert deleted is True
    assert await test_cache.get("delete") is None


async def test_cache_expiration(test_cache: CacheService):
    await test_cache.set("temporary", "expires", ttl=1)

    assert await test_cache.exists("temporary")

    await asyncio.sleep(1.2)

    assert await test_cache.get("temporary") is None


async def test_invalid_cache_ttl(test_cache: CacheService):
    with pytest.raises(ValueError):
        await test_cache.set("invalid", "value", ttl=0)
