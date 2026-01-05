# Order Service

## Overview
Order Service manages the complete order lifecycle and orchestrates distributed transactions using the Saga pattern for the Agricultural Platform. It handles order creation, state management, and coordinates with payment, product, and logistics services.

## Features
- Order creation and management
- Shopping cart functionality
- Order state machine (Pending, Confirmed, Paid, Shipped, Delivered, Cancelled)
- Saga orchestration for distributed transactions
- Order history and tracking
- Bulk order support
- Order cancellation and refunds
- Invoice generation

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8084**

## API Documentation
- Swagger UI: http://localhost:8084/swagger-ui.html
- OpenAPI Docs: http://localhost:8084/v3/api-docs

## Database
- Database Name: `agri_order`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `order.created` - New order created events
- `order.confirmed` - Order confirmed events
- `order.cancelled` - Order cancelled events
- `order.completed` - Order completed events
- `saga.payment.initiate` - Initiate payment saga step
- `saga.inventory.reserve` - Reserve inventory saga step

### Consumes:
- `payment.completed` - Payment completion events
- `payment.failed` - Payment failure events
- `product.inventory.updated` - Inventory update events
- `logistics.shipment.created` - Shipment creation events

## Saga Orchestration
The service implements the Saga pattern for distributed transactions:
1. Order Creation
2. Inventory Reservation
3. Payment Processing
4. Shipment Creation
5. Order Completion

Each step has compensating transactions for rollback in case of failures.

## Monitoring
- Health: http://localhost:8084/actuator/health
- Metrics: http://localhost:8084/actuator/metrics
- Prometheus: http://localhost:8084/actuator/prometheus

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
docker build -t order-service .
docker run -p 8084:8084 order-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
