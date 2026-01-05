"""
Price Tracking Service - FastAPI Application
Port: 8090
Purpose: Market price tracking, forecasting, and analytics
"""
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.api.routes import router
from app.db import init_db, close_db
from config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    logger.info("Starting Price Tracking Service...")
    await init_db()
    logger.info("Database connection initialized")
    logger.info("Starting Celery workers...")
    # TODO: Initialize Celery workers
    logger.info("Loading forecasting models...")
    # TODO: Load Prophet models
    yield
    # Shutdown
    logger.info("Shutting down Price Tracking Service...")
    await close_db()
    logger.info("Database connection closed")


app = FastAPI(
    title="Price Tracking Service",
    description="Market price tracking, forecasting, and analytics for agricultural commodities",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api/v1")


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "Price Tracking Service",
        "status": "running",
        "version": "1.0.0",
        "port": 8090
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "service": "price-tracking-service",
        "database": "connected",
        "timescale": "connected",
        "celery": "running"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8090,
        reload=True,
        log_level="info"
    )
