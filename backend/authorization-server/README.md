# Authorization Server

OAuth2 Authorization Server for the AgriBusiness platform using Spring Authorization Server.

## Overview

The Authorization Server provides centralized authentication and authorization for all microservices in the AgriBusiness ecosystem. It implements OAuth2 and OpenID Connect (OIDC) protocols for secure token-based authentication.

## Features

- OAuth2 Authorization Server implementation
- Support for multiple grant types:
  - Authorization Code Flow (recommended for web apps)
  - Authorization Code Flow with PKCE (for mobile apps)
  - Client Credentials Flow (for service-to-service communication)
  - Resource Owner Password Credentials (for legacy support)
- JWT token generation and validation
- OpenID Connect 1.0 support
- Integration with Eureka Service Registry
- In-memory and database-backed client registration
- Customizable token expiration policies

## Configuration

### Port
- **Default Port**: 9000

### OAuth2 Clients

The Authorization Server is pre-configured with the following OAuth2 clients:

#### 1. API Gateway Client
- **Client ID**: `api-gateway`
- **Client Secret**: `gateway-secret`
- **Grant Types**: Authorization Code, Refresh Token
- **Redirect URIs**:
  - http://localhost:8080/login/oauth2/code/api-gateway
  - http://localhost:8080/authorized
- **Scopes**: openid, profile, read, write

#### 2. Mobile App Client
- **Client ID**: `mobile-app`
- **Client Secret**: `mobile-secret`
- **Grant Types**: Authorization Code (with PKCE), Refresh Token
- **Redirect URI**: com.agribusiness.mobile://authorized
- **Scopes**: openid, profile, read, write
- **PKCE**: Required

#### 3. Service Client
- **Client ID**: `service-client`
- **Client Secret**: `service-secret`
- **Grant Types**: Client Credentials
- **Scopes**: service:read, service:write

#### 4. Web Client
- **Client ID**: `web-client`
- **Client Secret**: `web-secret`
- **Grant Types**: Password, Refresh Token
- **Scopes**: read, write

### Test Users

The following test users are configured:

| Username | Password   | Roles              |
|----------|------------|--------------------|
| admin    | admin123   | ADMIN, USER        |
| user     | user123    | USER               |
| farmer   | farmer123  | FARMER, USER       |
| buyer    | buyer123   | BUYER, USER        |

## Setup Instructions

### 1. Build and Run

```bash
# Build the project
mvn clean install

# Run the Authorization Server
mvn spring-boot:run

# Or run the JAR
java -jar target/authorization-server-1.0.0.jar
```

### 2. Access the Authorization Server

- **Authorization Endpoint**: http://localhost:9000/oauth2/authorize
- **Token Endpoint**: http://localhost:9000/oauth2/token
- **JWK Set Endpoint**: http://localhost:9000/oauth2/jwks
- **Introspection Endpoint**: http://localhost:9000/oauth2/introspect
- **Revocation Endpoint**: http://localhost:9000/oauth2/revoke
- **User Info Endpoint**: http://localhost:9000/userinfo
- **H2 Console**: http://localhost:9000/h2-console (development only)

## OAuth2 Grant Flows

### 1. Authorization Code Flow

Used for web applications with a backend server.

```bash
# Step 1: Get Authorization Code
# Open in browser:
http://localhost:9000/oauth2/authorize?response_type=code&client_id=api-gateway&redirect_uri=http://localhost:8080/authorized&scope=openid%20profile%20read%20write

# Step 2: Exchange code for token
curl -X POST http://localhost:9000/oauth2/token \
  -u api-gateway:gateway-secret \
  -d "grant_type=authorization_code" \
  -d "code=YOUR_AUTHORIZATION_CODE" \
  -d "redirect_uri=http://localhost:8080/authorized"
```

### 2. Client Credentials Flow

Used for service-to-service communication.

```bash
curl -X POST http://localhost:9000/oauth2/token \
  -u service-client:service-secret \
  -d "grant_type=client_credentials" \
  -d "scope=service:read service:write"
```

### 3. Password Grant (Resource Owner Password Credentials)

Used for legacy applications (not recommended for new applications).

```bash
curl -X POST http://localhost:9000/oauth2/token \
  -u web-client:web-secret \
  -d "grant_type=password" \
  -d "username=user" \
  -d "password=user123" \
  -d "scope=read write"
```

### 4. Refresh Token

Used to obtain a new access token using a refresh token.

```bash
curl -X POST http://localhost:9000/oauth2/token \
  -u api-gateway:gateway-secret \
  -d "grant_type=refresh_token" \
  -d "refresh_token=YOUR_REFRESH_TOKEN"
```

## Token Information

### Access Token
- **Default Expiration**: 1 hour (3600 seconds)
- **Format**: JWT (JSON Web Token)
- **Usage**: Include in the Authorization header as `Bearer {token}`

### Refresh Token
- **Default Expiration**: 7 days (604800 seconds)
- **Usage**: Exchange for a new access token when it expires

### Token Response Example

```json
{
  "access_token": "eyJraWQiOiI...",
  "refresh_token": "eyJraWQiOiI...",
  "scope": "openid profile read write",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

## JWT Token Structure

### Header
```json
{
  "alg": "RS256",
  "typ": "JWT",
  "kid": "unique-key-id"
}
```

### Payload
```json
{
  "sub": "user",
  "aud": "api-gateway",
  "iss": "http://localhost:9000",
  "exp": 1234567890,
  "iat": 1234564290,
  "scope": ["read", "write"],
  "authorities": ["ROLE_USER"]
}
```

## Integration with Microservices

### Resource Server Configuration

Microservices acting as resource servers should configure JWT validation:

```yaml
spring:
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: http://localhost:9000
          jwk-set-uri: http://localhost:9000/oauth2/jwks
```

### Security Configuration Example

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(authorize -> authorize
                .requestMatchers("/public/**").permitAll()
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2
                .jwt(Customizer.withDefaults())
            );
        return http.build();
    }
}
```

## Database Configuration

### Development (H2 In-Memory)

The default configuration uses H2 in-memory database for development:

```yaml
spring:
  datasource:
    url: jdbc:h2:mem:authdb
    driver-class-name: org.h2.Driver
```

### Production (PostgreSQL)

For production, configure PostgreSQL:

```yaml
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/authdb
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
    driver-class-name: org.postgresql.Driver

  jpa:
    database-platform: org.hibernate.dialect.PostgreSQLDialect
    hibernate:
      ddl-auto: validate
```

Don't forget to uncomment the PostgreSQL dependency in `pom.xml` and remove the H2 dependency.

## Security Best Practices

1. **Use HTTPS in Production**: Always use HTTPS for the authorization server in production
2. **Secure Client Secrets**: Store client secrets securely using environment variables or a secrets manager
3. **Rotate Keys Regularly**: Rotate JWT signing keys periodically
4. **Short-Lived Access Tokens**: Keep access token expiration short (1-2 hours)
5. **PKCE for Mobile Apps**: Always require PKCE for mobile and single-page applications
6. **Database-Backed Storage**: Use database-backed storage for tokens and clients in production
7. **Enable CORS Carefully**: Configure CORS policies appropriately for your use case
8. **Monitor Token Usage**: Implement logging and monitoring for token issuance and validation

## Monitoring and Health Checks

### Health Check

```bash
curl http://localhost:9000/actuator/health
```

### Metrics

```bash
curl http://localhost:9000/actuator/metrics
```

### Available Actuator Endpoints

- Health: http://localhost:9000/actuator/health
- Info: http://localhost:9000/actuator/info
- Metrics: http://localhost:9000/actuator/metrics
- Environment: http://localhost:9000/actuator/env

## Troubleshooting

### Invalid Token Error
- Verify the token hasn't expired
- Check that the token was issued by this authorization server
- Ensure the JWT signing key matches between authorization server and resource servers

### Client Authentication Failed
- Verify client ID and secret are correct
- Check that the client is registered in the authorization server
- Ensure the grant type is allowed for the client

### Redirect URI Mismatch
- Verify the redirect URI matches exactly (including trailing slashes)
- Check that the redirect URI is registered for the client

### CORS Errors
- Configure CORS appropriately in the authorization server
- Ensure the client application is sending the correct headers

## Dependencies

- Spring Boot 3.2.1
- Spring Authorization Server 1.2.1
- Spring Security
- Spring Data JPA
- H2 Database (development)
- Spring Cloud Netflix Eureka Client
- Spring Cloud Config Client
- Spring Boot Actuator

## Related Services

- **Service Registry**: http://localhost:8761
- **Config Server**: http://localhost:8888
- **API Gateway**: http://localhost:8080

## Future Enhancements

- Database-backed OAuth2 client registration
- User registration and management API
- Multi-factor authentication (MFA)
- Social login integration (Google, Facebook, etc.)
- Custom consent page
- Token revocation tracking
- Audit logging
- Rate limiting

## Contact

For issues or questions, contact the AgriBusiness Security team.
