# Price Tracking Service

Market price tracking, forecasting, and analytics microservice for agricultural commodities.

## Features

- Real-time price tracking
- Historical price data storage with TimescaleDB
- Price forecasting using Prophet
- Price trend analysis
- Multi-commodity price comparison
- Price alerts and notifications
- Background task processing with Celery
- Market data integration

## Technology Stack

- **Framework**: FastAPI 0.104+
- **Python**: 3.11
- **Forecasting**: Prophet, Statsmodels
- **Database**: PostgreSQL with asyncpg
- **Time Series DB**: TimescaleDB
- **Cache**: Redis
- **Task Queue**: Celery
- **Message Queue**: Kafka
- **Server**: Uvicorn

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the service:
```bash
python main.py
```

5. Start Celery worker (in a separate terminal):
```bash
celery -A app.celery worker --loglevel=info
```

6. Start Celery beat (for scheduled tasks):
```bash
celery -A app.celery beat --loglevel=info
```

The service will be available at `http://localhost:8090`

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8090/api/docs`
- ReDoc: `http://localhost:8090/api/redoc`

## API Endpoints

### Price Data
- `GET /api/v1/prices/current` - Get current market prices
- `GET /api/v1/prices/history/{commodity_id}` - Get historical price data
- `POST /api/v1/prices/update` - Trigger price update

### Forecasting
- `GET /api/v1/prices/forecast/{commodity_id}` - Get price forecast

### Analytics
- `GET /api/v1/prices/trends` - Get price trends
- `GET /api/v1/prices/compare` - Compare prices across commodities

### Alerts
- `GET /api/v1/prices/alerts` - Get price alerts
- `POST /api/v1/prices/alerts` - Create price alert

## Configuration

Key configuration in `config.py`:

- `UPDATE_INTERVAL`: Price update frequency (5 minutes)
- `FORECAST_HORIZON_DAYS`: Forecast period (30 days)
- `PROPHET_SEASONALITY_MODE`: Forecasting seasonality mode
- `CACHE_TTL`: Cache duration for price data

## TimescaleDB

This service uses TimescaleDB for efficient time-series data storage. Ensure TimescaleDB is installed and configured:

```sql
CREATE EXTENSION IF NOT EXISTS timescaledb;
```

## Celery Tasks

Background tasks include:
- Periodic price updates
- Forecast generation
- Alert checking
- Data aggregation

## Development

Run with auto-reload:
```bash
uvicorn main:app --reload --port 8090
```

Run tests:
```bash
pytest
```

Monitor Celery tasks with Flower:
```bash
celery -A app.celery flower
```

## Docker

Build and run with Docker:
```bash
docker build -t price-tracking-service .
docker run -p 8090:8090 price-tracking-service
```

## License

Proprietary - AgriBusiness Platform
