"""
Analytics Service - Business logic for analytics operations
"""
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta, date
import json
from app.models.schemas import (
    DashboardMetrics,
    SalesAnalytics,
    FarmerPerformance,
    ProductAnalytics,
    TrendingProduct,
    ChurnPrediction,
    CustomReport,
    TimeRange
)


class AnalyticsService:
    """Service for analytics operations"""

    def __init__(self, db: AsyncSession, redis_client):
        self.db = db
        self.redis = redis_client

    def _get_date_range(self, time_range: TimeRange, start_date: Optional[date] = None, end_date: Optional[date] = None):
        """Calculate date range based on time_range enum"""
        today = date.today()

        if time_range == TimeRange.CUSTOM:
            return start_date, end_date
        elif time_range == TimeRange.TODAY:
            return today, today
        elif time_range == TimeRange.YESTERDAY:
            yesterday = today - timedelta(days=1)
            return yesterday, yesterday
        elif time_range == TimeRange.LAST_7_DAYS:
            return today - timedelta(days=7), today
        elif time_range == TimeRange.LAST_30_DAYS:
            return today - timedelta(days=30), today
        elif time_range == TimeRange.LAST_90_DAYS:
            return today - timedelta(days=90), today
        elif time_range == TimeRange.THIS_MONTH:
            return today.replace(day=1), today
        elif time_range == TimeRange.LAST_MONTH:
            first_day_last_month = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
            last_day_last_month = today.replace(day=1) - timedelta(days=1)
            return first_day_last_month, last_day_last_month
        elif time_range == TimeRange.THIS_YEAR:
            return today.replace(month=1, day=1), today

        return today - timedelta(days=30), today

    async def get_dashboard_metrics(self, time_range: TimeRange) -> DashboardMetrics:
        """Get main dashboard metrics"""
        start_date, end_date = self._get_date_range(time_range)

        # Check cache first
        cache_key = f"dashboard:{time_range.value}:{start_date}:{end_date}"
        if self.redis:
            cached = await self.redis.get(cache_key)
            if cached:
                return DashboardMetrics(**json.loads(cached))

        # Mock data - Replace with actual database queries
        metrics = DashboardMetrics(
            total_orders=1250,
            total_revenue=4567890.50,
            total_farmers=850,
            total_buyers=320,
            active_listings=2340,
            completed_orders=1100,
            pending_orders=120,
            cancelled_orders=30,
            average_order_value=3654.31,
            order_growth_rate=15.5,
            revenue_growth_rate=22.3,
            top_selling_products=[
                {"product_id": "P001", "name": "Rice (Premium)", "quantity": 5000, "revenue": 250000},
                {"product_id": "P002", "name": "Potato", "quantity": 8000, "revenue": 160000},
                {"product_id": "P003", "name": "Tomato", "quantity": 3000, "revenue": 120000},
            ],
            recent_activity=[
                {"type": "order", "description": "New order placed", "timestamp": datetime.now().isoformat()},
                {"type": "user", "description": "New farmer registered", "timestamp": datetime.now().isoformat()},
            ]
        )

        # Cache the result
        if self.redis:
            await self.redis.setex(cache_key, 300, json.dumps(metrics.dict()))

        return metrics

    async def get_sales_analytics(
        self,
        time_range: TimeRange,
        start_date: Optional[date],
        end_date: Optional[date],
        category_id: Optional[str],
        region: Optional[str]
    ) -> SalesAnalytics:
        """Get sales analytics with trends"""
        start_date, end_date = self._get_date_range(time_range, start_date, end_date)

        # Mock data - Replace with actual TimescaleDB queries
        return SalesAnalytics(
            period=f"{start_date} to {end_date}",
            total_sales=2345678.90,
            total_orders=650,
            average_order_value=3608.74,
            total_quantity=15000,
            top_products=[
                {"product_id": "P001", "name": "Rice", "sales": 500000},
                {"product_id": "P002", "name": "Potato", "sales": 300000},
            ],
            sales_by_category=[
                {"category": "Grains", "sales": 800000, "percentage": 34.1},
                {"category": "Vegetables", "sales": 650000, "percentage": 27.7},
            ],
            sales_trend=[
                {"date": "2026-01-01", "sales": 50000, "orders": 25},
                {"date": "2026-01-02", "sales": 65000, "orders": 32},
            ]
        )

    async def get_farmer_performance(self, farmer_id: str, time_range: TimeRange) -> FarmerPerformance:
        """Get farmer performance metrics"""
        start_date, end_date = self._get_date_range(time_range)

        # Mock data - Replace with actual database queries
        return FarmerPerformance(
            farmer_id=farmer_id,
            farmer_name="Md. Abdul Karim",
            total_sales=125000.50,
            total_orders=45,
            total_products=12,
            average_rating=4.7,
            total_reviews=38,
            completion_rate=97.8,
            response_time_hours=2.5,
            top_products=[
                {"product_id": "P001", "name": "Rice", "orders": 20, "revenue": 80000},
            ],
            sales_trend=[
                {"date": "2026-01-01", "sales": 5000},
                {"date": "2026-01-02", "sales": 7500},
            ]
        )

    async def get_product_analytics(self, product_id: str, time_range: TimeRange) -> ProductAnalytics:
        """Get product analytics"""
        # Mock data - Replace with actual queries
        return ProductAnalytics(
            product_id=product_id,
            product_name="Premium Rice",
            total_views=1250,
            total_orders=85,
            total_quantity=2500,
            total_revenue=125000.00,
            conversion_rate=6.8,
            average_rating=4.6,
            trend="up"
        )

    async def get_trending_products(self, limit: int, category_id: Optional[str]) -> List[TrendingProduct]:
        """Get trending products"""
        # Mock data - Replace with Redis sorted sets + database queries
        return [
            TrendingProduct(
                product_id="P001",
                product_name="Rice (Premium)",
                category="Grains",
                views_today=250,
                orders_today=15,
                trending_score=92.5,
                rank=1
            ),
            TrendingProduct(
                product_id="P002",
                product_name="Potato",
                category="Vegetables",
                views_today=180,
                orders_today=12,
                trending_score=85.3,
                rank=2
            ),
        ][:limit]

    async def get_revenue_analytics(
        self,
        time_range: TimeRange,
        start_date: Optional[date],
        end_date: Optional[date],
        include_forecast: bool
    ):
        """Get revenue analytics with optional forecasting"""
        # Mock data - Replace with actual queries and ML forecasting
        from app.models.schemas import RevenueReport

        return RevenueReport(
            period=f"{time_range.value}",
            total_revenue=3456789.50,
            gross_margin=1234567.80,
            net_profit=987654.30,
            commission_earned=172839.50,
            refunds=45678.20,
            revenue_by_category=[
                {"category": "Grains", "revenue": 1500000},
                {"category": "Vegetables", "revenue": 1200000},
            ],
            revenue_trend=[
                {"date": "2026-01-01", "revenue": 50000},
                {"date": "2026-01-02", "revenue": 65000},
            ],
            forecast=[
                {"date": "2026-01-06", "predicted_revenue": 70000}
            ] if include_forecast else None
        )

    async def get_regional_analytics(self, time_range: TimeRange):
        """Get regional analytics"""
        # Mock data
        from app.models.schemas import RegionalAnalytics

        return [
            RegionalAnalytics(
                region="Dhaka",
                total_sales=1500000,
                total_orders=350,
                total_farmers=200,
                total_buyers=120,
                top_products=[{"product_id": "P001", "name": "Rice", "sales": 500000}],
                growth_rate=18.5
            ),
            RegionalAnalytics(
                region="Chittagong",
                total_sales=980000,
                total_orders=220,
                total_farmers=150,
                total_buyers=85,
                top_products=[{"product_id": "P002", "name": "Potato", "sales": 300000}],
                growth_rate=12.3
            ),
        ]

    async def generate_custom_report(self, report: CustomReport, background_tasks) -> str:
        """Generate custom analytics report"""
        import uuid
        report_id = str(uuid.uuid4())

        # Add background task to generate report
        # background_tasks.add_task(self._generate_report_task, report_id, report)

        return report_id

    async def get_churn_predictions(
        self,
        user_type: Optional[str],
        risk_level: Optional[str],
        limit: int
    ) -> List[ChurnPrediction]:
        """Get churn predictions for users"""
        # Mock data - Replace with ML model predictions
        return [
            ChurnPrediction(
                user_id="U001",
                user_type="farmer",
                churn_probability=0.75,
                risk_level="high",
                last_activity=datetime.now() - timedelta(days=45),
                days_inactive=45,
                recommended_actions=[
                    "Send personalized email",
                    "Offer special discount",
                    "Schedule follow-up call"
                ]
            ),
        ][:limit]

    async def get_realtime_metrics(self) -> Dict[str, Any]:
        """Get real-time metrics from Redis"""
        if not self.redis:
            return {}

        # Get real-time counters from Redis
        metrics = {
            "active_users": await self.redis.get("realtime:active_users") or 0,
            "orders_today": await self.redis.get("realtime:orders_today") or 0,
            "revenue_today": await self.redis.get("realtime:revenue_today") or 0,
            "products_viewed_hour": await self.redis.get("realtime:products_viewed_hour") or 0,
        }

        return metrics

    async def track_event(self, event_data: dict, background_tasks):
        """Track analytics event"""
        if self.redis:
            # Increment counters
            event_type = event_data.get("type")
            if event_type == "product_view":
                await self.redis.incr("realtime:products_viewed_hour")
            elif event_type == "order_created":
                await self.redis.incr("realtime:orders_today")

            # Add to event stream for processing
            await self.redis.lpush("analytics:events", json.dumps(event_data))
