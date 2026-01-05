# Agricultural Supply Chain & Market Linkage Platform

A comprehensive digital ecosystem connecting farmers directly with buyers, eliminating middlemen exploitation and providing AI-powered agricultural services.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.2.1-brightgreen.svg)](https://spring.io/projects/spring-boot)
[![Angular](https://img.shields.io/badge/Angular-21+-red.svg)](https://angular.io/)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)

## Problem Statement

Farmers in Bangladesh face significant challenges:
- **40-60% price loss** due to middlemen exploitation
- **Lack of transparency** in market pricing
- **20-30% post-harvest losses** due to poor storage
- **Limited access** to buyers, logistics, and credit
- **Inefficient supply chain** with multiple intermediaries

## Our Solution

A microservices-based platform that provides:

### Core Features

- **Direct Marketplace**: Connect 50,000+ farmers with 5,000+ buyers
- **Price Intelligence**: Real-time and historical market prices across Bangladesh
- **AI/ML Services**: Crop disease detection, yield prediction, demand forecasting
- **Logistics Integration**: Cold storage booking, transportation scheduling
- **Financial Services**: Payment processing, escrow, micro-loans, credit scoring
- **Transparency**: Blockchain-inspired transaction records, ratings & reviews

### Success Metrics (Year 1)

- **50,000+ farmers** registered
- **$5M+ GMV** (Gross Merchandise Value)
- **20% income increase** for farmers
- **15% reduction** in post-harvest losses
- **99.9% uptime** with <500ms API response time

## Architecture

### Microservices

| Service | Port | Technology | Description |
|---------|------|------------|-------------|
| **Auth Service** | 8081 | Spring Boot | JWT authentication, OTP-based login |
| **User Service** | 8082 | Spring Boot | Profile management, KYC verification |
| **Product Service** | 8083 | Spring Boot | Catalog, inventory, search |
| **Order Service** | 8084 | Spring Boot | Order lifecycle, saga orchestration |
| **Payment Service** | 8085 | Spring Boot | bKash integration, escrow |
| **Logistics Service** | 8086 | Spring Boot | Shipment tracking, cold storage |
| **Analytics Service** | 8087 | Python/FastAPI | Real-time metrics, BI reporting |
| **Image Service** | 8088 | Python/FastAPI | Image processing, disease detection |
| **Notification Service** | 8089 | Spring Boot | SMS, email, push notifications |
| **Price Tracking Service** | 8090 | Python/FastAPI | Market prices, forecasting |
| **Weather Service** | 8091 | Spring Boot | Weather forecasts, farming advice |
| **ML Service** | 8092 | Python/FastAPI | ML predictions, recommendations |

### Technology Stack

#### Frontend
- **Framework**: Angular 21+ (Standalone Components)
- **State Management**: NgRx Signals + Store
- **UI**: Angular Material 17+ + Tailwind CSS 3.4+
- **PWA**: Angular Service Worker (offline-first)
- **i18n**: Bengali + English

#### Backend - Spring Boot Services
- **Framework**: Spring Boot 3.2.x
- **Java**: 17 (LTS)
- **Security**: Spring Security 6.x + OAuth2
- **Database**: Spring Data JPA + QueryDSL
- **Messaging**: Spring Kafka, RabbitMQ
- **Resilience**: Resilience4j
- **Monitoring**: Actuator + Micrometer

#### Backend - Python Services
- **Framework**: FastAPI 0.104+
- **Python**: 3.11
- **ML**: TensorFlow 2.15, PyTorch 2.1, Scikit-learn
- **Data**: Pandas, NumPy, Polars
- **CV**: OpenCV, YOLO v8, ResNet-50

#### Databases & Storage
- **Primary**: PostgreSQL 15.x (sharded by region)
- **Cache**: Redis 7.x (cluster mode)
- **Search**: ElasticSearch 8.x
- **NoSQL**: MongoDB 6.x
- **Time-Series**: TimescaleDB
- **Object Storage**: MinIO / AWS S3

#### Message Brokers
- **Event Streaming**: Apache Kafka 3.6
- **Task Queue**: RabbitMQ 3.12

#### Infrastructure
- **Containerization**: Docker 24.x
- **Orchestration**: Kubernetes 1.28+
- **CI/CD**: GitHub Actions
- **Monitoring**: Prometheus + Grafana
- **Logging**: ELK Stack
- **Tracing**: Jaeger / OpenTelemetry

## Project Structure

```
AgriBusiness/
├── backend/
│   ├── auth-service/           # Authentication & JWT (Spring Boot)
│   ├── user-service/           # User profiles & verification (Spring Boot)
│   ├── product-service/        # Product catalog (Spring Boot)
│   ├── order-service/          # Order management (Spring Boot)
│   ├── payment-service/        # Payments & escrow (Spring Boot)
│   ├── logistics-service/      # Logistics & tracking (Spring Boot)
│   ├── notification-service/   # Notifications (Spring Boot)
│   ├── weather-service/        # Weather data (Spring Boot)
│   ├── analytics-service/      # Analytics & BI (Python/FastAPI)
│   ├── image-service/          # Image processing (Python/FastAPI)
│   ├── price-tracking-service/ # Price tracking (Python/FastAPI)
│   └── ml-service/             # ML models (Python/FastAPI)
├── frontend/
│   └── agri-web/               # Angular 21+ web app
├── infrastructure/
│   ├── docker/                 # Docker configurations
│   ├── kubernetes/             # K8s manifests
│   └── terraform/              # Infrastructure as Code
└── docs/                       # Documentation
```

## Quick Start

### Prerequisites

- Java 17
- Python 3.11
- Node.js 20+
- Docker & Docker Compose
- PostgreSQL 15+
- Redis 7+
- Kafka 3.6

### Backend Setup

#### Spring Boot Services

```bash
cd backend/auth-service
mvn clean install
mvn spring-boot:run
```

Repeat for other Spring Boot services (user, product, order, payment, logistics, notification, weather).

#### Python Services

```bash
cd backend/analytics-service
pip install -r requirements.txt
uvicorn main:app --reload --port 8087
```

Repeat for other Python services (image, price-tracking, ml).

### Frontend Setup

```bash
cd frontend/agri-web
npm install
ng serve
```

Navigate to `http://localhost:4200`

### Using Docker Compose

```bash
docker-compose up -d
```

## Development Roadmap

### Phase 1: MVP (Months 1-2) ✅ Setup Complete
- [x] Project structure and service scaffolding
- [ ] Authentication & User Management
- [ ] Product Catalog
- [ ] Basic Search
- [ ] Order Management
- [ ] Payment Integration (bKash)
- [ ] SMS Notifications
- [ ] Basic Admin Panel

### Phase 2: Enhanced Features (Months 3-4)
- [ ] Logistics Integration
- [ ] Price Tracking
- [ ] Analytics Dashboard
- [ ] PWA Mobile App
- [ ] Multi-language Support
- [ ] Rating & Review System

### Phase 3: Advanced Features (Months 5-6)
- [ ] ML Disease Detection
- [ ] Recommendation Engine
- [ ] Cold Storage Booking
- [ ] Micro-loan Marketplace
- [ ] Advanced Analytics
- [ ] Community Forum

### Phase 4: Scale & Optimize (Months 7-12)
- [ ] Performance Tuning
- [ ] Load Testing
- [ ] Security Hardening
- [ ] Multi-region Deployment
- [ ] Advanced Features based on feedback

## API Documentation

Once services are running, access API documentation:

- **Auth Service**: http://localhost:8081/swagger-ui.html
- **User Service**: http://localhost:8082/swagger-ui.html
- **Product Service**: http://localhost:8083/swagger-ui.html
- **Analytics Service**: http://localhost:8087/api/docs
- **ML Service**: http://localhost:8092/api/docs

## Testing

### Unit Tests

```bash
# Spring Boot services
mvn test

# Python services
pytest
```

### Integration Tests

```bash
# Spring Boot services
mvn verify

# Python services
pytest tests/integration
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

**Project Team**: architecture@agriplatform.bd

## Acknowledgments

- Bangladesh Department of Agricultural Marketing (DAM)
- Trading Corporation of Bangladesh (TCB)
- Local farmer cooperatives
- Technology partners

---

**Built with**: Spring Boot, FastAPI, Angular, PostgreSQL, Redis, Kafka, TensorFlow, and ❤️ for Bangladesh's farmers.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
