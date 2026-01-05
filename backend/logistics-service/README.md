# Logistics Service

## Overview
Logistics Service manages shipment tracking and cold storage for the Agricultural Platform. It handles delivery logistics, real-time tracking, cold chain management, and integration with third-party logistics providers.

## Features
- Shipment creation and management
- Real-time tracking and GPS integration
- Cold chain monitoring and alerts
- Temperature and humidity tracking
- Delivery partner management
- Route optimization
- Proof of delivery (POD)
- Warehouse and cold storage management
- Last-mile delivery tracking

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8086**

## API Documentation
- Swagger UI: http://localhost:8086/swagger-ui.html
- OpenAPI Docs: http://localhost:8086/v3/api-docs

## Database
- Database Name: `agri_logistics`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `logistics.shipment.created` - Shipment created events
- `logistics.shipment.updated` - Shipment status updated events
- `logistics.delivered` - Delivery completion events
- `logistics.cold-chain.alert` - Temperature violation alerts
- `logistics.delay.alert` - Delivery delay notifications

### Consumes:
- `order.confirmed` - Order confirmation for shipment creation
- `payment.completed` - Payment completion to initiate shipping
- `weather.alert` - Weather alerts affecting logistics

## Cold Chain Features
- Real-time temperature monitoring
- Automated alerts for temperature deviations
- Cold storage facility management
- Compliance reporting
- Quality assurance tracking

## Monitoring
- Health: http://localhost:8086/actuator/health
- Metrics: http://localhost:8086/actuator/metrics
- Prometheus: http://localhost:8086/actuator/prometheus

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
docker build -t logistics-service .
docker run -p 8086:8086 logistics-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings
- GPS tracking API credentials
- Cold chain monitoring settings

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
