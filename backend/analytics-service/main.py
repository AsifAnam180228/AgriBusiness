"""
Analytics Service - FastAPI Application
Port: 8087
Purpose: Real-time analytics, business intelligence, and reporting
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
    logger.info("Starting Analytics Service...")
    await init_db()
    logger.info("Database connection initialized")
    yield
    # Shutdown
    logger.info("Shutting down Analytics Service...")
    await close_db()
    logger.info("Database connection closed")


app = FastAPI(
    title="Analytics Service",
    description="Real-time analytics, business intelligence, and reporting for agricultural platform",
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
        "service": "Analytics Service",
        "status": "running",
        "version": "1.0.0",
        "port": 8087
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "service": "analytics-service",
        "database": "connected"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8087,
        reload=True,
        log_level="info"
    )
