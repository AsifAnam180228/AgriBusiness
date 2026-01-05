# Notification Service

## Overview
Notification Service manages multi-channel notification delivery for the Agricultural Platform. It handles SMS, email, push notifications, and in-app messaging to keep users informed about orders, deliveries, weather alerts, and system updates.

## Features
- Multi-channel notification delivery (SMS, Email, Push, In-App)
- Notification templates and personalization
- Scheduled notifications
- Bulk notification support
- Notification preferences management
- Delivery status tracking
- Retry mechanism for failed deliveries
- Priority-based notification routing
- Multi-language support

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching and queuing)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8089**

## API Documentation
- Swagger UI: http://localhost:8089/swagger-ui.html
- OpenAPI Docs: http://localhost:8089/v3/api-docs

## Database
- Database Name: `agri_notification`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `notification.sent` - Notification delivery success events
- `notification.failed` - Notification delivery failure events

### Consumes:
- `auth.otp.send` - OTP sending requests
- `order.created` - Order creation notifications
- `order.confirmed` - Order confirmation notifications
- `payment.completed` - Payment success notifications
- `logistics.shipment.created` - Shipment creation notifications
- `logistics.delivered` - Delivery completion notifications
- `weather.alert` - Weather alert notifications
- `user.verified` - User verification notifications

## Notification Channels
### SMS
- Twilio integration
- SMS gateway support
- OTP delivery
- Transactional alerts

### Email
- SMTP configuration
- HTML email templates
- Attachment support
- Email tracking

### Push Notifications
- Firebase Cloud Messaging (FCM)
- Apple Push Notification Service (APNS)
- Web push notifications

### In-App Notifications
- Real-time WebSocket notifications
- Notification history
- Read/unread status

## Monitoring
- Health: http://localhost:8089/actuator/health
- Metrics: http://localhost:8089/actuator/metrics
- Prometheus: http://localhost:8089/actuator/prometheus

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
docker build -t notification-service .
docker run -p 8089:8089 notification-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings
- SMS gateway credentials
- Email SMTP settings
- Push notification credentials

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
