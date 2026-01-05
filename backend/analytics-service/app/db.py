"""
Database connection and session management
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy.pool import NullPool
import redis.asyncio as redis
from config import settings
import logging

logger = logging.getLogger(__name__)

# SQLAlchemy Base
Base = declarative_base()

# Async engines
main_engine = None
timescale_engine = None
SessionLocal = None
TimescaleSessionLocal = None

# Redis client
redis_client = None


async def init_db():
    """Initialize database connections"""
    global main_engine, timescale_engine, SessionLocal, TimescaleSessionLocal, redis_client

    try:
        # PostgreSQL connection
        main_engine = create_async_engine(
            settings.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://"),
            poolclass=NullPool,
            echo=settings.DEBUG,
        )

        # TimescaleDB connection
        timescale_engine = create_async_engine(
            settings.TIMESCALE_URL.replace("postgresql://", "postgresql+asyncpg://"),
            poolclass=NullPool,
            echo=settings.DEBUG,
        )

        SessionLocal = async_sessionmaker(
            main_engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

        TimescaleSessionLocal = async_sessionmaker(
            timescale_engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

        # Redis connection
        redis_client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            password=settings.REDIS_PASSWORD if settings.REDIS_PASSWORD else None,
            decode_responses=True
        )

        logger.info("Database connections initialized successfully")

    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


async def close_db():
    """Close database connections"""
    global main_engine, timescale_engine, redis_client

    if main_engine:
        await main_engine.dispose()
    if timescale_engine:
        await timescale_engine.dispose()
    if redis_client:
        await redis_client.close()

    logger.info("Database connections closed")


async def get_db() -> AsyncSession:
    """Get database session"""
    async with SessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_timescale_db() -> AsyncSession:
    """Get TimescaleDB session"""
    async with TimescaleSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_redis():
    """Get Redis client"""
    return redis_client
