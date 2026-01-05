"""
Configuration settings for Image Service
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "Image Service"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_images"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 3
    REDIS_PASSWORD: str = ""

    # Kafka
    KAFKA_BOOTSTRAP_SERVERS: List[str] = ["localhost:9092"]
    KAFKA_CONSUMER_GROUP: str = "image-service-group"
    KAFKA_TOPICS: List[str] = [
        "image.uploaded",
        "disease.detected",
        "crop.analyzed"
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
    INTERNAL_API_KEY: str = "image-internal-key-change-in-production"

    # Image Processing
    MAX_IMAGE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_IMAGE_TYPES: List[str] = ["image/jpeg", "image/png", "image/jpg"]
    IMAGE_STORAGE_PATH: str = "./uploads/images"
    THUMBNAIL_SIZE: tuple = (256, 256)

    # ML Models
    DISEASE_MODEL_PATH: str = "./models/disease_detection"
    CROP_MODEL_PATH: str = "./models/crop_classification"
    MODEL_CONFIDENCE_THRESHOLD: float = 0.75

    # Processing
    MAX_BATCH_SIZE: int = 32
    PROCESSING_TIMEOUT: int = 300  # 5 minutes

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
