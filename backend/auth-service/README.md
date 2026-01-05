# Auth Service

Authentication and Authorization service for the Agricultural Supply Chain Platform.

## Overview

The Auth Service handles user registration, login, JWT token generation/validation, OTP-based authentication, and password management.

## Features

- User registration with phone number validation
- OTP-based authentication
- JWT token generation (access + refresh tokens)
- Multi-factor authentication support
- Password reset workflow
- Session management
- Role-based access control (RBAC)
- Account lockout after failed login attempts
- Device fingerprinting
- Token refresh mechanism

## Technology Stack

- **Framework**: Spring Boot 3.2.1
- **Java**: 17 (LTS)
- **Database**: PostgreSQL 15+
- **Cache**: Redis 7+
- **Security**: Spring Security 6 + JWT
- **Messaging**: Apache Kafka
- **Documentation**: SpringDoc OpenAPI 3

## Database Tables

1. **users** - Core user credentials and status
2. **refresh_tokens** - Refresh token registry with device info
3. **otp_records** - OTP generation and verification tracking
4. **oauth_providers** - Social login provider mappings (future)
5. **security_audit_log** - Security event logging (future)

## API Endpoints

### Public Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register new user (farmer/buyer) |
| POST | `/auth/login` | Login with phone number and password |
| POST | `/auth/send-otp` | Send OTP to phone number |
| POST | `/auth/verify-otp` | Verify OTP and issue tokens |
| POST | `/auth/refresh` | Refresh access token |
| POST | `/auth/forgot-password` | Initiate password reset |
| POST | `/auth/reset-password` | Reset password using OTP |

### Protected Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/logout` | Logout and revoke refresh token |
| GET | `/auth/validate` | Validate JWT token (internal) |

## Configuration

### Environment Variables

```properties
# Database
SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/agri_auth
SPRING_DATASOURCE_USERNAME=postgres
SPRING_DATASOURCE_PASSWORD=postgres

# Redis
SPRING_DATA_REDIS_HOST=localhost
SPRING_DATA_REDIS_PORT=6379

# Kafka
SPRING_KAFKA_BOOTSTRAP_SERVERS=localhost:9092

# JWT
JWT_SECRET=your-secret-key-here
JWT_ACCESS_TOKEN_EXPIRY=900000
JWT_REFRESH_TOKEN_EXPIRY=604800000
```

## Security Features

1. **Password Hashing**: BCrypt with strength 10
2. **JWT Tokens**:
   - Access Token: 15 minutes expiry
   - Refresh Token: 7 days expiry
3. **Rate Limiting**: 10 OTP requests per hour per phone number
4. **Account Lockout**: After 5 failed login attempts (1 hour lockout)
5. **OTP Expiry**: 5 minutes
6. **OTP Attempts**: Maximum 3 verification attempts

## Event Publishing

The service publishes following Kafka events:

- `user.registered` - When new user registers
- `user.login` - On successful login
- `user.logout` - On logout
- `notification.send` - For OTP SMS/Email

## How to Run

### Prerequisites

- Java 17+
- Maven 3.8+
- PostgreSQL 15+
- Redis 7+
- Apache Kafka 3.6+

### Steps

1. **Clone the repository**
   ```bash
   cd backend/auth-service
   ```

2. **Configure database**
   ```bash
   createdb agri_auth
   ```

3. **Update application.yml** with your database credentials

4. **Build the project**
   ```bash
   mvn clean install
   ```

5. **Run the service**
   ```bash
   mvn spring-boot:run
   ```

6. **Access Swagger UI**
   ```
   http://localhost:8081/swagger-ui.html
   ```

## Testing

```bash
# Run unit tests
mvn test

# Run integration tests
mvn verify
```

## API Documentation

Once the service is running, access the interactive API documentation at:
- Swagger UI: http://localhost:8081/swagger-ui.html
- OpenAPI JSON: http://localhost:8081/v3/api-docs

## Monitoring

Health check and metrics are available at:
- Health: http://localhost:8081/actuator/health
- Metrics: http://localhost:8081/actuator/metrics
- Prometheus: http://localhost:8081/actuator/prometheus

## Sample Requests

### Register User

```bash
curl -X POST http://localhost:8081/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "phoneNumber": "01712345678",
    "password": "Password@123",
    "role": "ROLE_FARMER",
    "district": "Dhaka"
  }'
```

### Login

```bash
curl -X POST http://localhost:8081/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "phoneNumber": "01712345678",
    "password": "Password@123"
  }'
```

### Send OTP

```bash
curl -X POST http://localhost:8081/auth/send-otp \
  -H "Content-Type: application/json" \
  -d '{
    "phoneNumber": "01712345678",
    "type": "LOGIN"
  }'
```

## License

Copyright 2026 - Agricultural Supply Chain Platform
