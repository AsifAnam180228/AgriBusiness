"""
API routes for Analytics Service
"""
from fastapi import APIRouter, Depends, HTTPException, Query, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from datetime import datetime, date

from app.db import get_db, get_timescale_db, get_redis
from app.models.schemas import (
    DashboardMetrics,
    SalesAnalytics,
    FarmerPerformance,
    ProductAnalytics,
    RegionalAnalytics,
    RevenueReport,
    AnalyticsQuery,
    ExportRequest,
    ExportResponse,
    TrendingProduct,
    ChurnPrediction,
    CustomReport,
    TimeRange,
    ExportFormat
)
from app.services.analytics_service import AnalyticsService
from app.services.export_service import ExportService

router = APIRouter()


@router.get("/analytics/dashboard", response_model=DashboardMetrics)
async def get_dashboard_metrics(
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    db: AsyncSession = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Get main dashboard metrics including orders, revenue, users, and recent activity
    """
    analytics_service = AnalyticsService(db, redis_client)
    try:
        metrics = await analytics_service.get_dashboard_metrics(time_range)
        return metrics
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch dashboard metrics: {str(e)}")


@router.get("/analytics/sales", response_model=SalesAnalytics)
async def get_sales_analytics(
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    category_id: Optional[str] = None,
    region: Optional[str] = None,
    db: AsyncSession = Depends(get_timescale_db)
):
    """
    Get detailed sales analytics with trends and breakdowns
    """
    analytics_service = AnalyticsService(db, None)
    try:
        sales_data = await analytics_service.get_sales_analytics(
            time_range, start_date, end_date, category_id, region
        )
        return sales_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch sales analytics: {str(e)}")


@router.get("/analytics/farmers/{farmer_id}", response_model=FarmerPerformance)
async def get_farmer_performance(
    farmer_id: str,
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    db: AsyncSession = Depends(get_db)
):
    """
    Get performance metrics for a specific farmer
    """
    analytics_service = AnalyticsService(db, None)
    try:
        performance = await analytics_service.get_farmer_performance(farmer_id, time_range)
        return performance
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch farmer performance: {str(e)}")


@router.get("/analytics/products/trending", response_model=List[TrendingProduct])
async def get_trending_products(
    limit: int = Query(10, ge=1, le=100),
    category_id: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Get trending products based on views, orders, and engagement
    """
    analytics_service = AnalyticsService(db, redis_client)
    try:
        trending = await analytics_service.get_trending_products(limit, category_id)
        return trending
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch trending products: {str(e)}")


@router.get("/analytics/products/{product_id}", response_model=ProductAnalytics)
async def get_product_analytics(
    product_id: str,
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    db: AsyncSession = Depends(get_db)
):
    """
    Get analytics for a specific product
    """
    analytics_service = AnalyticsService(db, None)
    try:
        product_data = await analytics_service.get_product_analytics(product_id, time_range)
        return product_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch product analytics: {str(e)}")


@router.get("/analytics/revenue", response_model=RevenueReport)
async def get_revenue_analytics(
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    include_forecast: bool = False,
    db: AsyncSession = Depends(get_timescale_db)
):
    """
    Get revenue analytics with forecasting
    """
    analytics_service = AnalyticsService(db, None)
    try:
        revenue_data = await analytics_service.get_revenue_analytics(
            time_range, start_date, end_date, include_forecast
        )
        return revenue_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch revenue analytics: {str(e)}")


@router.get("/analytics/regions", response_model=List[RegionalAnalytics])
async def get_regional_analytics(
    time_range: TimeRange = Query(TimeRange.LAST_30_DAYS),
    db: AsyncSession = Depends(get_db)
):
    """
    Get regional comparison analytics
    """
    analytics_service = AnalyticsService(db, None)
    try:
        regional_data = await analytics_service.get_regional_analytics(time_range)
        return regional_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch regional analytics: {str(e)}")


@router.post("/analytics/reports", response_model=dict)
async def generate_custom_report(
    report: CustomReport,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Generate a custom analytics report
    """
    analytics_service = AnalyticsService(db, None)
    try:
        report_id = await analytics_service.generate_custom_report(report, background_tasks)
        return {
            "report_id": report_id,
            "status": "processing",
            "message": "Report generation started"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate report: {str(e)}")


@router.post("/analytics/export", response_model=ExportResponse)
async def export_analytics_data(
    export_request: ExportRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Export analytics data in various formats
    """
    export_service = ExportService(db)
    try:
        export_response = await export_service.create_export(export_request, background_tasks)
        return export_response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create export: {str(e)}")


@router.get("/analytics/export/{export_id}")
async def get_export_status(
    export_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Get export job status and download URL
    """
    export_service = ExportService(db)
    try:
        status = await export_service.get_export_status(export_id)
        return status
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Export not found: {str(e)}")


@router.get("/analytics/churn/predictions", response_model=List[ChurnPrediction])
async def get_churn_predictions(
    user_type: Optional[str] = Query(None, regex="^(farmer|buyer)$"),
    risk_level: Optional[str] = Query(None, regex="^(low|medium|high)$"),
    limit: int = Query(50, ge=1, le=500),
    db: AsyncSession = Depends(get_db)
):
    """
    Get user churn predictions for proactive retention
    """
    analytics_service = AnalyticsService(db, None)
    try:
        predictions = await analytics_service.get_churn_predictions(user_type, risk_level, limit)
        return predictions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch churn predictions: {str(e)}")


@router.get("/analytics/metrics/realtime")
async def get_realtime_metrics(
    redis_client = Depends(get_redis)
):
    """
    Get real-time metrics from Redis cache
    """
    analytics_service = AnalyticsService(None, redis_client)
    try:
        metrics = await analytics_service.get_realtime_metrics()
        return metrics
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch realtime metrics: {str(e)}")


@router.post("/analytics/events/track")
async def track_event(
    event_data: dict,
    background_tasks: BackgroundTasks,
    redis_client = Depends(get_redis)
):
    """
    Track custom analytics event
    """
    analytics_service = AnalyticsService(None, redis_client)
    try:
        await analytics_service.track_event(event_data, background_tasks)
        return {"status": "success", "message": "Event tracked"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to track event: {str(e)}")
