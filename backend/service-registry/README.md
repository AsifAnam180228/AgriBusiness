# Service Registry (Eureka Server)

The Service Registry is a Netflix Eureka Server that provides service discovery for all microservices in the AgriBusiness ecosystem.

## Features

- **Service Discovery**: Centralized registry for all microservices
- **Health Monitoring**: Tracks service health and availability
- **Load Balancing Support**: Enables client-side load balancing
- **Self-Preservation Mode**: Prevents mass de-registration during network issues
- **Dashboard**: Web-based dashboard for monitoring registered services
- **Security**: Basic authentication for dashboard access

## Port

- **8761**

## Prerequisites

- Java 17+
- Maven 3.6+

## Configuration

### Dashboard Access

- URL: `http://localhost:8761`
- Username: `admin`
- Password: `admin123`

### Environment Variables

```bash
SERVER_PORT=8761
EUREKA_HOSTNAME=localhost
```

## Running the Service

```bash
mvn clean install
mvn spring-boot:run
```

## Docker Support

```bash
docker build -t agribusiness/service-registry .
docker run -p 8761:8761 agribusiness/service-registry
```

## Registered Services

The following services should register with this Eureka server:

1. API Gateway (8080)
2. Auth Service (8081)
3. User Service (8082)
4. Product Service (8083)
5. Order Service (8084)
6. Payment Service (8085)
7. Logistics Service (8086)
8. Analytics Service (8087)
9. Image Service (8088)
10. Notification Service (8089)
11. Price Tracking Service (8090)
12. Weather Service (8091)
13. ML Service (8092)

## Health Check

```
http://localhost:8761/actuator/health
```

## API Endpoints

- Dashboard: `http://localhost:8761/`
- Service Registry: `http://localhost:8761/eureka/apps`
- Health: `http://localhost:8761/actuator/health`
- Metrics: `http://localhost:8761/actuator/metrics`

## Client Configuration

Services should include this configuration to register with Eureka:

```yaml
eureka:
  client:
    service-url:
      defaultZone: http://admin:admin123@localhost:8761/eureka/
    register-with-eureka: true
    fetch-registry: true
  instance:
    prefer-ip-address: true
    lease-renewal-interval-in-seconds: 10
```

## Monitoring

Access the Eureka dashboard at `http://localhost:8761` to view:
- Registered instances
- Service health status
- Renewal metrics
- System status

## Security

The Eureka dashboard is protected with HTTP Basic Authentication:
- Change default credentials in production
- Use HTTPS in production environments
- Configure proper firewall rules

## Self-Preservation Mode

Eureka's self-preservation mode is enabled to prevent mass service de-registration during network issues:
- Threshold: 85% renewal rate
- Eviction interval: 60 seconds
