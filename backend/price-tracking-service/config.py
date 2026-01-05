"""
Configuration settings for Price Tracking Service
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "Price Tracking Service"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_prices"
    TIMESCALE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_timescale"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 4
    REDIS_PASSWORD: str = ""

    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/5"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/6"
    CELERY_TASK_TRACK_STARTED: bool = True
    CELERY_TASK_TIME_LIMIT: int = 1800  # 30 minutes

    # Kafka
    KAFKA_BOOTSTRAP_SERVERS: List[str] = ["localhost:9092"]
    KAFKA_CONSUMER_GROUP: str = "price-tracking-service-group"
    KAFKA_TOPICS: List[str] = [
        "price.updated",
        "market.data",
        "forecast.generated"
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
    INTERNAL_API_KEY: str = "price-internal-key-change-in-production"

    # Price Tracking
    UPDATE_INTERVAL: int = 300  # 5 minutes
    PRICE_HISTORY_DAYS: int = 365
    FORECAST_HORIZON_DAYS: int = 30
    MIN_DATA_POINTS: int = 30

    # External APIs
    MARKET_API_ENDPOINT: str = ""
    MARKET_API_KEY: str = ""

    # Forecasting
    PROPHET_SEASONALITY_MODE: str = "multiplicative"
    PROPHET_CHANGEPOINT_PRIOR_SCALE: float = 0.05
    CONFIDENCE_INTERVAL: float = 0.95

    # Cache
    CACHE_TTL: int = 300  # 5 minutes
    FORECAST_CACHE_TTL: int = 3600  # 1 hour

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
