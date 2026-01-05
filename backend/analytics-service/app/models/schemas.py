"""
Pydantic models for request/response schemas
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime, date
from enum import Enum


class TimeRange(str, Enum):
    """Time range options"""
    TODAY = "today"
    YESTERDAY = "yesterday"
    LAST_7_DAYS = "last_7_days"
    LAST_30_DAYS = "last_30_days"
    LAST_90_DAYS = "last_90_days"
    THIS_MONTH = "this_month"
    LAST_MONTH = "last_month"
    THIS_YEAR = "this_year"
    CUSTOM = "custom"


class ExportFormat(str, Enum):
    """Export format options"""
    CSV = "csv"
    EXCEL = "excel"
    JSON = "json"
    PDF = "pdf"


class DashboardMetrics(BaseModel):
    """Dashboard overview metrics"""
    total_orders: int
    total_revenue: float
    total_farmers: int
    total_buyers: int
    active_listings: int
    completed_orders: int
    pending_orders: int
    cancelled_orders: int
    average_order_value: float
    order_growth_rate: float
    revenue_growth_rate: float
    top_selling_products: List[Dict[str, Any]]
    recent_activity: List[Dict[str, Any]]


class SalesAnalytics(BaseModel):
    """Sales analytics data"""
    period: str
    total_sales: float
    total_orders: int
    average_order_value: float
    total_quantity: int
    top_products: List[Dict[str, Any]]
    sales_by_category: List[Dict[str, Any]]
    sales_trend: List[Dict[str, Any]]


class FarmerPerformance(BaseModel):
    """Farmer performance metrics"""
    farmer_id: str
    farmer_name: str
    total_sales: float
    total_orders: int
    total_products: int
    average_rating: float
    total_reviews: int
    completion_rate: float
    response_time_hours: float
    top_products: List[Dict[str, Any]]
    sales_trend: List[Dict[str, Any]]


class ProductAnalytics(BaseModel):
    """Product popularity and trend analytics"""
    product_id: str
    product_name: str
    total_views: int
    total_orders: int
    total_quantity: int
    total_revenue: float
    conversion_rate: float
    average_rating: float
    trend: str  # "up", "down", "stable"


class RegionalAnalytics(BaseModel):
    """Regional sales comparison"""
    region: str
    total_sales: float
    total_orders: int
    total_farmers: int
    total_buyers: int
    top_products: List[Dict[str, Any]]
    growth_rate: float


class RevenueReport(BaseModel):
    """Revenue analytics"""
    period: str
    total_revenue: float
    gross_margin: float
    net_profit: float
    commission_earned: float
    refunds: float
    revenue_by_category: List[Dict[str, Any]]
    revenue_trend: List[Dict[str, Any]]
    forecast: Optional[List[Dict[str, Any]]] = None


class AnalyticsQuery(BaseModel):
    """Analytics query parameters"""
    time_range: TimeRange = TimeRange.LAST_30_DAYS
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    farmer_id: Optional[str] = None
    buyer_id: Optional[str] = None
    product_id: Optional[str] = None
    category_id: Optional[str] = None
    region: Optional[str] = None
    limit: int = Field(default=10, ge=1, le=100)


class ExportRequest(BaseModel):
    """Data export request"""
    report_type: str
    format: ExportFormat
    query: AnalyticsQuery
    include_charts: bool = False


class ExportResponse(BaseModel):
    """Export response"""
    export_id: str
    download_url: str
    expires_at: datetime
    file_size: int
    format: str


class TrendingProduct(BaseModel):
    """Trending product data"""
    product_id: str
    product_name: str
    category: str
    views_today: int
    orders_today: int
    trending_score: float
    rank: int


class ChurnPrediction(BaseModel):
    """User churn prediction"""
    user_id: str
    user_type: str  # "farmer" or "buyer"
    churn_probability: float
    risk_level: str  # "low", "medium", "high"
    last_activity: datetime
    days_inactive: int
    recommended_actions: List[str]


class CustomReport(BaseModel):
    """Custom report configuration"""
    report_name: str
    metrics: List[str]
    dimensions: List[str]
    filters: Dict[str, Any]
    aggregation: str  # "sum", "avg", "count", "min", "max"
    group_by: Optional[List[str]] = None
