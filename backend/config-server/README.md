# Config Server

Centralized Configuration Server for AgriBusiness Microservices platform using Spring Cloud Config.

## Overview

The Config Server provides externalized configuration management for all microservices in the AgriBusiness ecosystem. It supports versioned configuration storage using Git and allows for dynamic configuration updates without service restarts.

## Features

- Centralized configuration management
- Git-based configuration versioning
- Support for multiple environments (dev, test, prod)
- Dynamic configuration refresh
- Secure configuration access with Basic Authentication
- Integration with Eureka Service Registry

## Configuration

### Port
- **Default Port**: 8888

### Authentication
- **Username**: config
- **Password**: config123

### Git Repository

By default, the Config Server uses a local Git repository at `${user.home}/agribusiness-config`.

To switch to a remote Git repository, update `application.yml`:

```yaml
spring:
  cloud:
    config:
      server:
        git:
          uri: https://github.com/your-org/agribusiness-config.git
          username: ${GIT_USERNAME}
          password: ${GIT_PASSWORD}
          default-label: main
```

## Setup Instructions

### 1. Create Local Git Repository

```bash
# Create config directory
mkdir ~/agribusiness-config
cd ~/agribusiness-config

# Initialize Git repository
git init

# Create configuration files for each service
# Example: application.yml, user-service.yml, product-service.yml, etc.

# Commit configurations
git add .
git commit -m "Initial configuration"
```

### 2. Configuration File Structure

```
agribusiness-config/
├── application.yml              # Common configuration for all services
├── application-dev.yml          # Development environment
├── application-prod.yml         # Production environment
├── user-service.yml             # User Service specific configuration
├── product-service.yml          # Product Service specific configuration
├── order-service.yml            # Order Service specific configuration
└── ...                          # Other service configurations
```

### 3. Build and Run

```bash
# Build the project
mvn clean install

# Run the Config Server
mvn spring-boot:run

# Or run the JAR
java -jar target/config-server-1.0.0.jar
```

## Accessing Configurations

### Via HTTP Endpoints

```bash
# Get configuration for a service
curl http://config:config123@localhost:8888/user-service/default

# Get configuration for a specific profile
curl http://config:config123@localhost:8888/user-service/dev

# Get configuration from a specific label (branch)
curl http://config:config123@localhost:8888/user-service/dev/master
```

### URL Patterns

The Config Server supports the following URL patterns:

- `/{application}/{profile}[/{label}]`
- `/{application}-{profile}.yml`
- `/{label}/{application}-{profile}.yml`
- `/{application}-{profile}.properties`
- `/{label}/{application}-{profile}.properties`

Where:
- **application**: Service name (e.g., user-service)
- **profile**: Environment profile (e.g., dev, prod)
- **label**: Git branch or tag (default: master)

## Client Configuration

Microservices should include the following in their `bootstrap.yml` or `application.yml`:

```yaml
spring:
  cloud:
    config:
      uri: http://localhost:8888
      username: config
      password: config123
      fail-fast: true
      retry:
        max-attempts: 6
        initial-interval: 1000
        max-interval: 2000
        multiplier: 1.1
```

## Dynamic Configuration Refresh

Services can refresh their configuration without restart:

```bash
# Trigger refresh on a service (requires Spring Boot Actuator)
curl -X POST http://localhost:8080/actuator/refresh
```

## Health Check

```bash
curl http://localhost:8888/actuator/health
```

## Dependencies

- Spring Boot 3.2.1
- Spring Cloud Config Server 2023.0.0
- Spring Cloud Netflix Eureka Client
- Spring Boot Actuator
- Spring Security

## Security

The Config Server is secured with Basic Authentication. All microservices must provide valid credentials when fetching configurations.

## Monitoring

Access the Actuator endpoints for monitoring:
- Health: http://localhost:8888/actuator/health
- Info: http://localhost:8888/actuator/info
- Metrics: http://localhost:8888/actuator/metrics

## Best Practices

1. **Never commit sensitive data** (passwords, API keys) directly in configuration files
2. Use **environment variables** or **encrypted properties** for sensitive data
3. Use **profiles** to separate configurations for different environments
4. Keep configuration files **versioned** in Git for audit trail
5. Use **meaningful commit messages** when updating configurations
6. Test configuration changes in **non-production environments** first

## Troubleshooting

### Config Server cannot find Git repository
- Verify the Git repository path is correct
- Ensure the repository is initialized with at least one commit
- Check Git credentials if using a remote repository

### Services cannot connect to Config Server
- Verify Config Server is running on port 8888
- Check network connectivity
- Verify authentication credentials

### Configuration not updating
- Ensure `clone-on-start` is set to true
- Check the refresh-rate configuration
- Manually trigger refresh using `/actuator/refresh` endpoint

## Related Services

- **Service Registry**: http://localhost:8761
- **API Gateway**: http://localhost:8080
- **Authorization Server**: http://localhost:9000

## Contact

For issues or questions, contact the AgriBusiness DevOps team.
