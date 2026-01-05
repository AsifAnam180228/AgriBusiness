"""
Configuration settings for Analytics Service
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "Analytics Service"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_analytics"
    TIMESCALE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_timescale"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 2
    REDIS_PASSWORD: str = ""

    # Kafka
    KAFKA_BOOTSTRAP_SERVERS: List[str] = ["localhost:9092"]
    KAFKA_CONSUMER_GROUP: str = "analytics-service-group"
    KAFKA_TOPICS: List[str] = [
        "order.created",
        "order.completed",
        "order.cancelled",
        "payment.completed",
        "user.registered",
        "product.created",
        "analytics.event"
    ]

    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:4200",
        "http://localhost:3000"
    ]

    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"

    # API Keys
    API_KEY_HEADER: str = "X-API-Key"
    INTERNAL_API_KEY: str = "analytics-internal-key-change-in-production"

    # Analytics
    CACHE_TTL: int = 300  # 5 minutes
    BATCH_SIZE: int = 1000
    MAX_EXPORT_ROWS: int = 100000

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
