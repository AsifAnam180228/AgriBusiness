# User Service

## Overview
User Service manages user profile information and verification for the Agricultural Platform. It handles farmer profiles, buyer profiles, KYC verification, and user preferences.

## Features
- User profile management (farmers and buyers)
- KYC document upload and verification
- User role and permission management
- Profile picture and document storage
- User activity tracking
- Rating and review management

## Technology Stack
- Java 17
- Spring Boot 3.2.1
- PostgreSQL
- Redis (caching)
- Apache Kafka (event streaming)
- Spring Security (OAuth2 Resource Server)

## Port
- **8082**

## API Documentation
- Swagger UI: http://localhost:8082/swagger-ui.html
- OpenAPI Docs: http://localhost:8082/v3/api-docs

## Database
- Database Name: `agri_user`
- Default credentials: postgres/postgres

## Kafka Topics
### Produces:
- `user.created` - User profile created events
- `user.updated` - User profile updated events
- `user.verified` - User verification completed events

### Consumes:
- `auth.registered` - New user registration events

## Monitoring
- Health: http://localhost:8082/actuator/health
- Metrics: http://localhost:8082/actuator/metrics
- Prometheus: http://localhost:8082/actuator/prometheus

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
docker build -t user-service .
docker run -p 8082:8082 user-service
```

## Configuration
Key configuration properties in `application.yml`:
- Database connection settings
- Redis cache configuration
- Kafka broker settings
- Security settings

## Contributing
Please follow the project's coding standards and submit pull requests for any enhancements.
