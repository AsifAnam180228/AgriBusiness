# Product Service

## Overview
Product Service manages the product catalog and inventory for the Agricultural Platform. It handles product listings, categories, pricing, stock management, and quality certifications.

## Features
- Product catalog management
- Category and subcategory organization
- Real-time inventory tracking
- Price management and dynamic pricing
- Product quality certifications
- Image and media management
- Search and filtering capabilities
- Product recommendations

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8083**

## API Documentation
- Swagger UI: http://localhost:8083/swagger-ui.html
- OpenAPI Docs: http://localhost:8083/v3/api-docs

## Database
- Database Name: `agri_product`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `product.created` - New product listing events
- `product.updated` - Product information updated events
- `product.inventory.updated` - Inventory level changed events
- `product.price.updated` - Price changed events

### Consumes:
- `order.completed` - Update inventory after order completion
- `order.cancelled` - Restore inventory after order cancellation

## Monitoring
- Health: http://localhost:8083/actuator/health
- Metrics: http://localhost:8083/actuator/metrics
- Prometheus: http://localhost:8083/actuator/prometheus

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
docker build -t product-service .
docker run -p 8083:8083 product-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
