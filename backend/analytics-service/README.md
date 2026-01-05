# Analytics Service

## Overview
The Analytics Service provides real-time analytics, business intelligence, and reporting capabilities for the agricultural platform. It processes data from multiple services to generate insights on sales, farmer performance, product trends, and regional analytics.

## Port
**8087**

## Technology Stack
- **Framework**: FastAPI 0.104+
- **Python**: 3.11
- **Database**: PostgreSQL, TimescaleDB
- **Cache**: Redis
- **Message Queue**: Apache Kafka
- **Data Processing**: Pandas, NumPy, Polars
- **Time-Series**: Prophet

## Features

### Core Capabilities
- Real-time dashboard metrics
- Sales analytics with trend analysis
- Farmer performance tracking
- Product popularity and trending analysis
- Regional sales comparison
- Revenue forecasting
- Custom report generation
- Data export (CSV, Excel, JSON, PDF)
- User churn prediction
- Event tracking

### API Endpoints

#### Dashboard & Overview
- `GET /api/v1/analytics/dashboard` - Main dashboard metrics
- `GET /api/v1/analytics/metrics/realtime` - Real-time metrics

#### Sales Analytics
- `GET /api/v1/analytics/sales` - Detailed sales analytics
- `GET /api/v1/analytics/revenue` - Revenue analytics with forecasting

#### Performance Metrics
- `GET /api/v1/analytics/farmers/{farmer_id}` - Farmer performance
- `GET /api/v1/analytics/products/{product_id}` - Product analytics
- `GET /api/v1/analytics/products/trending` - Trending products

#### Regional & Comparative
- `GET /api/v1/analytics/regions` - Regional comparison

#### Reports & Export
- `POST /api/v1/analytics/reports` - Generate custom report
- `POST /api/v1/analytics/export` - Export analytics data
- `GET /api/v1/analytics/export/{export_id}` - Get export status

#### Predictions
- `GET /api/v1/analytics/churn/predictions` - User churn predictions

#### Event Tracking
- `POST /api/v1/analytics/events/track` - Track custom event

## Installation

### Prerequisites
- Python 3.11+
- PostgreSQL 15+
- TimescaleDB extension
- Redis 7+
- Apache Kafka

### Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the service:
```bash
python main.py
```

Or with uvicorn:
```bash
uvicorn main:app --host 0.0.0.0 --port 8087 --reload
```

## Configuration

Environment variables (`.env`):

```env
# Database
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/agri_analytics
TIMESCALE_URL=postgresql://postgres:postgres@localhost:5432/agri_timescale

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=2

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_CONSUMER_GROUP=analytics-service-group

# Security
SECRET_KEY=your-secret-key-change-in-production
INTERNAL_API_KEY=analytics-internal-key-change-in-production

# CORS
ALLOWED_ORIGINS=http://localhost:4200,http://localhost:3000
```

## Database Schema

### TimescaleDB Hypertables
- `price_history` - Product price changes over time
- `order_metrics` - Order counts and revenue time-series
- `user_activity` - User actions timeline
- `system_metrics` - System performance data

### Retention Policies
- Raw data: 90 days
- 1-hour aggregates: 1 year
- Daily aggregates: 5 years

## Integration Points

### Kafka Topics Consumed
- `order.created` - New order events
- `order.completed` - Completed orders
- `order.cancelled` - Cancelled orders
- `payment.completed` - Payment confirmations
- `user.registered` - New user registrations
- `product.created` - New product listings
- `analytics.event` - Custom analytics events

### External Services
- **Order Service**: Pull order data
- **User Service**: Pull user data
- **Product Service**: Pull product data
- **Payment Service**: Pull payment data

## Caching Strategy

### Redis Cache Keys
- `dashboard:{time_range}:{start_date}:{end_date}` - Dashboard metrics (TTL: 5 min)
- `realtime:active_users` - Active user count
- `realtime:orders_today` - Today's order count
- `realtime:revenue_today` - Today's revenue
- `realtime:products_viewed_hour` - Product views in last hour

## Analytics Algorithms

### Trending Products Score
```
trending_score = (views_today * 0.3) + (orders_today * 0.5) + (engagement_rate * 0.2)
```

### Churn Prediction
Uses historical user activity data to predict churn probability based on:
- Days since last activity
- Order frequency decline
- Engagement metrics

### Revenue Forecasting
Uses Prophet time-series model with:
- Historical revenue data
- Seasonal patterns
- External factors (weather, holidays)

## Performance

### Optimization Techniques
- Redis caching for frequently accessed metrics
- TimescaleDB continuous aggregates for fast queries
- Pre-computed materialized views
- Kafka Streams for real-time processing
- Async I/O for concurrent operations

### Expected Response Times
- Dashboard metrics: < 200ms (cached)
- Sales analytics: < 500ms
- Custom reports: Async processing
- Exports: Background jobs

## Monitoring

### Prometheus Metrics
- `analytics_requests_total` - Total API requests
- `analytics_request_duration_seconds` - Request latency
- `analytics_cache_hits_total` - Cache hit rate
- `analytics_export_jobs_total` - Export jobs created
- `analytics_kafka_lag` - Consumer lag

### Health Checks
- `GET /` - Basic health check
- `GET /health` - Detailed health check

## Development

### Run Tests
```bash
pytest tests/
```

### API Documentation
- Swagger UI: http://localhost:8087/api/docs
- ReDoc: http://localhost:8087/api/redoc
- OpenAPI JSON: http://localhost:8087/api/openapi.json

## Docker

Build and run with Docker:
```bash
docker build -t analytics-service .
docker run -p 8087:8087 analytics-service
```

## Future Enhancements
- Advanced ML-based forecasting models
- Real-time streaming analytics dashboard
- Automated anomaly detection
- A/B testing framework integration
- Custom dashboard builder
- Automated insights and recommendations

## Support
For issues and questions, contact: analytics-team@agriplatform.bd

## License
Proprietary - Agricultural Platform Team
