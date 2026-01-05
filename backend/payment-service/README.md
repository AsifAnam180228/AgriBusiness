# Payment Service

## Overview
Payment Service handles payment processing and escrow management for the Agricultural Platform. It integrates with payment gateways, manages escrow accounts, and ensures secure financial transactions between buyers and farmers.

## Features
- Payment gateway integration (Razorpay, Stripe, PayPal)
- Escrow account management
- Payment status tracking
- Refund processing
- Transaction history
- Multi-currency support
- Payment method management
- Fraud detection and prevention
- Settlement processing

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8085**

## API Documentation
- Swagger UI: http://localhost:8085/swagger-ui.html
- OpenAPI Docs: http://localhost:8085/v3/api-docs

## Database
- Database Name: `agri_payment`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `payment.initiated` - Payment initiation events
- `payment.completed` - Payment success events
- `payment.failed` - Payment failure events
- `payment.refunded` - Refund completion events
- `escrow.released` - Escrow release events

### Consumes:
- `order.created` - New order events for payment initiation
- `order.cancelled` - Order cancellation for refund processing
- `logistics.delivered` - Delivery confirmation for escrow release

## Security Features
- PCI DSS compliance
- Encrypted payment data
- Tokenization of sensitive information
- Fraud detection algorithms
- Two-factor authentication for high-value transactions

## Monitoring
- Health: http://localhost:8085/actuator/health
- Metrics: http://localhost:8085/actuator/metrics
- Prometheus: http://localhost:8085/actuator/prometheus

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
docker build -t payment-service .
docker run -p 8085:8085 payment-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings
- Payment gateway credentials (use environment variables)

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
