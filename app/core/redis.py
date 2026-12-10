import os
import redis
from app.core.config import settings


# Create a single client instance backed by the pool
r = redis.Redis(connection_pool=settings.redis_database_pool)

REDIS_URL = fr"redis://{settings.REDIS_PASSWORD}@{settings.REDIS_HOST}:{settings.REDIS_PORT}/{settings.REDIS_DB}"


def get_redis_client() -> redis.Redis:
    """Helper function to return the shared Redis client."""
    return r


