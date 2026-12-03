import json
from typing import Any

from redis.asyncio import Redis


class CacheService:
    def __init__(self, client: Redis, namespace: str = "nexuserp"):
        self.client = client
        self.namespace = namespace

    def build_key(self, key: str) -> str:
        return f"{self.namespace}:{key}"

    async def get(self, key: str) -> Any | None:
        value = await self.client.get(self.build_key(key))

        if value is None:
            return None

        return json.loads(value)

    async def set(self, key: str, value: Any, ttl: int = 300) -> None:
        if ttl <= 0:
            raise ValueError("Cache TTL must be positive.")

        await self.client.set(self.build_key(key), json.dumps(value), ex=ttl)

    async def delete(self, key: str) -> bool:
        deleted = await self.client.delete(self.build_key(key))
        return deleted > 0

    async def exists(self, key: str) -> bool:
        return bool(await self.client.exists(self.build_key(key)))
