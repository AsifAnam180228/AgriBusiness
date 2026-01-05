# Weather Service

## Overview
Weather Service provides weather forecasts and farming advice for the Agricultural Platform. It integrates with weather APIs, provides location-based forecasts, and offers AI-powered farming recommendations based on weather conditions.

## Features
- Real-time weather data
- 7-day and 14-day forecasts
- Location-based weather tracking
- Severe weather alerts
- Temperature and rainfall predictions
- Humidity and wind speed data
- Crop-specific farming advice
- Optimal planting and harvesting recommendations
- Pest and disease risk predictions
- Historical weather data analysis

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8091**

## API Documentation
- Swagger UI: http://localhost:8091/swagger-ui.html
- OpenAPI Docs: http://localhost:8091/v3/api-docs

## Database
- Database Name: `agri_weather`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `weather.alert` - Severe weather alert events
- `weather.forecast.updated` - Weather forecast update events
- `weather.farming.advice` - Farming advice based on weather

### Consumes:
- `user.location.updated` - User location updates for personalized forecasts

## Weather Data Sources
- OpenWeatherMap API
- WeatherAPI.com
- National weather services
- Agricultural meteorological data

## AI-Powered Features
- Machine learning models for yield prediction
- Crop-specific weather recommendations
- Optimal irrigation scheduling
- Pest outbreak predictions
- Disease risk assessment
- Harvest timing optimization

## Monitoring
- Health: http://localhost:8091/actuator/health
- Metrics: http://localhost:8091/actuator/metrics
- Prometheus: http://localhost:8091/actuator/prometheus

## Running the Service

### Prerequisites
- Java 17
- PostgreSQL 15+
- Redis 7+
- Apache Kafka 3.x

### Local Development
```bash
mvn clean install
mvn spring-boot:run
```

### Docker
```bash
docker build -t weather-service .
docker run -p 8091:8091 weather-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings
- Weather API credentials (use environment variables)

## API Rate Limits
- Weather API calls are cached to minimize external API usage
- Forecast data is refreshed every 6 hours
- Alerts are checked every 30 minutes

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
