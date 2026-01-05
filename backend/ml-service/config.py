"""
Configuration settings for ML Service
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "ML Service"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/agri_ml"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 5
    REDIS_PASSWORD: str = ""

    # Kafka
    KAFKA_BOOTSTRAP_SERVERS: List[str] = ["localhost:9092"]
    KAFKA_CONSUMER_GROUP: str = "ml-service-group"
    KAFKA_TOPICS: List[str] = [
        "prediction.requested",
        "model.trained",
        "recommendation.generated"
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
    INTERNAL_API_KEY: str = "ml-internal-key-change-in-production"

    # ML Models
    MODEL_STORAGE_PATH: str = "./models"
    TENSORFLOW_MODEL_PATH: str = "./models/tensorflow"
    PYTORCH_MODEL_PATH: str = "./models/pytorch"
    SKLEARN_MODEL_PATH: str = "./models/sklearn"

    # Model Configuration
    MODEL_VERSION: str = "1.0"
    MIN_CONFIDENCE_SCORE: float = 0.7
    MAX_BATCH_SIZE: int = 64
    MODEL_CACHE_SIZE: int = 5

    # Feature Engineering
    FEATURE_STORE_PATH: str = "./features"
    ENABLE_FEATURE_SCALING: bool = True
    ENABLE_FEATURE_SELECTION: bool = True

    # Training
    ENABLE_AUTO_TRAINING: bool = False
    TRAINING_DATA_PATH: str = "./data/training"
    VALIDATION_SPLIT: float = 0.2
    TEST_SPLIT: float = 0.1
    MAX_EPOCHS: int = 100
    EARLY_STOPPING_PATIENCE: int = 10

    # Prediction
    PREDICTION_TIMEOUT: int = 30  # seconds
    ENABLE_PREDICTION_CACHE: bool = True
    CACHE_TTL: int = 3600  # 1 hour

    # Recommendation System
    RECOMMENDATION_ALGORITHM: str = "collaborative_filtering"
    TOP_N_RECOMMENDATIONS: int = 10
    MIN_SIMILARITY_SCORE: float = 0.5

    # GPU Configuration
    USE_GPU: bool = False
    GPU_MEMORY_FRACTION: float = 0.8
    ALLOW_GPU_GROWTH: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
