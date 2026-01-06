# API Gateway Service

The API Gateway service acts as the single entry point for all client requests to the AgriBusiness microservices ecosystem.

## Features

- **Centralized Routing**: Routes requests to appropriate microservices
- **Load Balancing**: Distributes requests across service instances
- **JWT Authentication**: Validates JWT tokens for secured endpoints
- **Rate Limiting**: Redis-based rate limiting (100 req/s, burst 200)
- **Circuit Breaker**: Resilience4J for fault tolerance
- **CORS Configuration**: Cross-origin resource sharing support
- **Service Discovery**: Integration with Eureka for dynamic routing

## Port

- **8080**

## Routes

| Path | Service | Port |
|------|---------|------|
| /api/auth/** | auth-service | 8081 |
| /api/users/** | user-service | 8082 |
| /api/products/** | product-service | 8083 |
| /api/orders/** | order-service | 8084 |
| /api/payments/** | payment-service | 8085 |
| /api/logistics/** | logistics-service | 8086 |
| /api/analytics/** | analytics-service | 8087 |
| /api/images/** | image-service | 8088 |
| /api/notifications/** | notification-service | 8089 |
| /api/prices/** | price-tracking-service | 8090 |
| /api/weather/** | weather-service | 8091 |
| /api/ml/** | ml-service | 8092 |

## Prerequisites

- Java 17+
- Maven 3.6+
- Redis Server (for rate limiting)
- Eureka Service Registry (running on port 8761)
- Authorization Server (running on port 9000)

## Configuration

### Environment Variables

```bash
EUREKA_URL=http://localhost:8761/eureka/
REDIS_HOST=localhost
REDIS_PORT=6379
JWT_ISSUER_URI=http://localhost:9000
```

## Running the Service

```bash
mvn clean install
mvn spring-boot:run
```

## Docker Support

```bash
docker build -t agribusiness/api-gateway .
docker run -p 8080:8080 agribusiness/api-gateway
```

## Health Check

```
http://localhost:8080/actuator/health
```

## Testing Routes

```bash
# Health check
curl http://localhost:8080/actuator/health

# Test routing (requires authentication)
curl -H "Authorization: Bearer <JWT_TOKEN>" http://localhost:8080/api/users/profile
```

## Security

- Public endpoints: `/api/auth/**`, `/api/users/register`
- All other endpoints require valid JWT token
- CORS enabled for `http://localhost:3000` and `http://localhost:4200`

## Rate Limiting

- Default: 100 requests per second
- Burst capacity: 200 requests
- Based on IP address or user principal

## Circuit Breaker

- Sliding window: 10 calls
- Failure threshold: 50%
- Wait duration: 10 seconds
- Minimum calls: 5

## Monitoring

Access monitoring endpoints:
- Gateway routes: `http://localhost:8080/actuator/gateway/routes`
- Circuit breakers: `http://localhost:8080/actuator/circuitbreakers`
- Metrics: `http://localhost:8080/actuator/metrics`
