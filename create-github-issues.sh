#!/bin/bash

# Script to create all GitHub issues for the AgriBusiness platform
# Prerequisites: Install GitHub CLI (gh) and authenticate with 'gh auth login'

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Creating GitHub Issues for AgriBusiness${NC}"
echo -e "${BLUE}========================================${NC}"

# Check if gh CLI is installed
if ! command -v gh &> /dev/null; then
    echo -e "${YELLOW}GitHub CLI (gh) is not installed.${NC}"
    echo "Please install it from: https://cli.github.com/"
    echo "After installation, run: gh auth login"
    exit 1
fi

# Check if authenticated
if ! gh auth status &> /dev/null; then
    echo -e "${YELLOW}Not authenticated with GitHub CLI.${NC}"
    echo "Please run: gh auth login"
    exit 1
fi

echo -e "${GREEN}✓ GitHub CLI is installed and authenticated${NC}"

# Create labels first
echo -e "\n${BLUE}Creating labels...${NC}"

gh label create "phase:mvp" --color "0052CC" --description "MVP Phase (Months 1-2)" || true
gh label create "phase:enhanced" --color "36B37E" --description "Enhanced Features Phase (Months 3-4)" || true
gh label create "phase:advanced" --color "6554C0" --description "Advanced Features Phase (Months 5-6)" || true
gh label create "phase:infra" --color "97A0AF" --description "Infrastructure & DevOps" || true

gh label create "service:auth" --color "FFC400" --description "Authentication Service" || true
gh label create "service:user" --color "FFC400" --description "User Service" || true
gh label create "service:product" --color "FFC400" --description "Product Service" || true
gh label create "service:order" --color "FFC400" --description "Order Service" || true
gh label create "service:payment" --color "FFC400" --description "Payment Service" || true
gh label create "service:notification" --color "FFC400" --description "Notification Service" || true
gh label create "service:logistics" --color "FFC400" --description "Logistics Service" || true
gh label create "service:analytics" --color "FFC400" --description "Analytics Service" || true
gh label create "service:ml" --color "FFC400" --description "ML Service" || true
gh label create "service:price-tracking" --color "FFC400" --description "Price Tracking Service" || true
gh label create "service:image" --color "FFC400" --description "Image Service" || true
gh label create "service:weather" --color "FFC400" --description "Weather Service" || true
gh label create "service:frontend" --color "FFC400" --description "Frontend/Angular" || true
gh label create "service:admin" --color "FFC400" --description "Admin Panel" || true

gh label create "priority:high" --color "DE350B" --description "High Priority" || true
gh label create "priority:medium" --color "FF991F" --description "Medium Priority" || true
gh label create "priority:low" --color "97A0AF" --description "Low Priority" || true

gh label create "type:feature" --color "36B37E" --description "New Feature" || true
gh label create "type:bug" --color "DE350B" --description "Bug Fix" || true
gh label create "type:devops" --color "6554C0" --description "DevOps/Infrastructure" || true

echo -e "${GREEN}✓ Labels created${NC}"

# Phase 1: MVP Issues
echo -e "\n${BLUE}Creating Phase 1 (MVP) Issues...${NC}"

gh issue create --title "Implement Authentication Service" \
--body "## Description
Complete implementation of the Authentication Service with JWT token management.

## Tasks
- [ ] Implement user registration with phone number (OTP-based)
- [ ] Implement email/password registration
- [ ] Add multi-factor authentication (MFA) support
- [ ] Implement JWT token generation (access + refresh tokens)
- [ ] Add token validation and introspection
- [ ] Implement token refresh mechanism with rotation
- [ ] Add token revocation and blacklisting
- [ ] Implement session management across devices
- [ ] Set up role-based access control (RBAC)
- [ ] Add security audit logging
- [ ] Implement password reset workflow via OTP
- [ ] Add account lockout after failed attempts
- [ ] Add device fingerprinting for suspicious activity detection

## Acceptance Criteria
- All API endpoints are functional and tested
- JWT tokens are properly generated and validated
- Rate limiting is in place (10 attempts/hour per phone/IP)
- OTP system works with 6-digit OTP, 5-minute expiry
- Unit tests coverage > 80%

## Service
auth-service (Port: 8081)" \
--label "phase:mvp,service:auth,priority:high,type:feature"

gh issue create --title "Implement User Service" \
--body "## Description
Complete implementation of the User Service with profile management and verification.

## Tasks
- [ ] Implement farmer profile management
- [ ] Implement buyer profile management
- [ ] Add document upload and verification (KYC)
- [ ] Implement farmer verification workflow
- [ ] Implement buyer business verification
- [ ] Add user rating and review system
- [ ] Implement profile search and discovery
- [ ] Add user statistics and performance metrics
- [ ] Implement profile completion tracking
- [ ] Add avatar and document storage integration
- [ ] Implement certification management

## Acceptance Criteria
- Dual profile system works for farmers and buyers
- Document verification workflow is functional
- ElasticSearch integration for user search
- Rating system is implemented with 5-star ratings
- Profile completion percentage is calculated correctly
- Unit tests coverage > 80%

## Service
user-service (Port: 8082)" \
--label "phase:mvp,service:user,priority:high,type:feature"

gh issue create --title "Implement Product Service" \
--body "## Description
Complete implementation of the Product Service with catalog and inventory management.

## Tasks
- [ ] Implement product CRUD operations
- [ ] Add multi-image upload with primary image designation
- [ ] Implement product categorization with hierarchical categories
- [ ] Add inventory tracking and stock management
- [ ] Implement quality grading system (Grade A, B, C)
- [ ] Add organic certification tracking
- [ ] Implement product search with advanced filters
- [ ] Add geographic search (products within X km)
- [ ] Implement product recommendations
- [ ] Add product view tracking
- [ ] Implement price history tracking
- [ ] Add bulk listing support for farmers

## Acceptance Criteria
- PostgreSQL + MongoDB hybrid storage works
- ElasticSearch integration with Bengali analyzer
- Geo-spatial queries are functional
- Image pipeline with automatic thumbnail generation
- Redis caching for popular products
- Real-time inventory updates
- Unit tests coverage > 80%

## Service
product-service (Port: 8083)" \
--label "phase:mvp,service:product,priority:high,type:feature"

gh issue create --title "Implement Order Service with Saga Pattern" \
--body "## Description
Complete implementation of the Order Service with distributed transaction management.

## Tasks
- [ ] Implement order creation and validation
- [ ] Add order lifecycle state machine (10+ states)
- [ ] Implement multi-item order support
- [ ] Add order status tracking with events
- [ ] Implement Saga orchestration for distributed transactions
- [ ] Add order cancellation with compensation logic
- [ ] Implement order history and filtering
- [ ] Add bulk order handling
- [ ] Implement delivery scheduling
- [ ] Add order invoice generation
- [ ] Implement failed order retry mechanism

## Acceptance Criteria
- Saga pattern is properly implemented
- Event sourcing logs all state changes
- State machine validates all transitions
- Compensation logic handles failures
- Split orders work for multiple farmers
- WebSocket notifications for real-time updates
- Unit tests coverage > 80%
- Integration tests for saga workflows

## Service
order-service (Port: 8084)" \
--label "phase:mvp,service:order,priority:high,type:feature"

gh issue create --title "Implement Payment Service with bKash Integration" \
--body "## Description
Complete implementation of the Payment Service with bKash payment gateway.

## Tasks
- [ ] Integrate bKash payment gateway
- [ ] Implement payment processing with idempotency
- [ ] Add escrow management (hold funds until delivery)
- [ ] Implement payment status tracking and reconciliation
- [ ] Add refund processing with approval workflow
- [ ] Implement failed payment retry mechanism
- [ ] Add payment method management
- [ ] Implement transaction history and reporting
- [ ] Add invoice generation
- [ ] Implement payment webhook handling
- [ ] Add basic fraud detection rules
- [ ] Implement payment analytics

## Acceptance Criteria
- bKash integration is functional
- Idempotency prevents duplicate charges
- Escrow system holds payments until delivery confirmation
- Circuit breaker handles gateway failures
- Webhook signatures are verified
- Retry logic with exponential backoff works
- PCI compliance (no card data storage)
- Unit tests coverage > 80%

## Service
payment-service (Port: 8085)" \
--label "phase:mvp,service:payment,priority:high,type:feature"

gh issue create --title "Implement Notification Service" \
--body "## Description
Complete implementation of the Notification Service with SMS and email support.

## Tasks
- [ ] Implement SMS notification delivery
- [ ] Add email notification delivery
- [ ] Implement notification template management
- [ ] Add user notification preferences handling
- [ ] Implement notification scheduling and batching
- [ ] Add delivery status tracking and retry
- [ ] Implement notification history
- [ ] Add priority-based queuing (HIGH, MEDIUM, LOW)
- [ ] Implement bulk notification sending
- [ ] Add notification analytics (delivery rate)
- [ ] Implement rate limiting to prevent spam
- [ ] Add unsubscribe management

## Acceptance Criteria
- SMS gateway integration is functional
- Email service integration works
- Template engine supports dynamic variables
- Priority queues are properly configured
- Dead letter queue handles failures
- Rate limiting (max 10 SMS/hour per user)
- User preferences are honored
- Unit tests coverage > 80%

## Service
notification-service (Port: 8089)" \
--label "phase:mvp,service:notification,priority:high,type:feature"

gh issue create --title "Implement Admin Panel - Basic Features" \
--body "## Description
Create a basic admin panel for managing users, verifications, and monitoring.

## Tasks
- [ ] Implement user management dashboard
- [ ] Add verification request review interface
- [ ] Implement document verification workflow
- [ ] Add user search and filtering
- [ ] Implement basic analytics dashboard
- [ ] Add system health monitoring
- [ ] Implement admin user management
- [ ] Add audit log viewer

## Acceptance Criteria
- Admin can view and manage all users
- Verification requests can be approved/rejected
- Document viewer is functional
- Search and filters work properly
- Basic metrics are displayed
- Only admin users can access the panel
- Unit tests coverage > 80%

## Service
admin panel (Angular)" \
--label "phase:mvp,service:admin,priority:medium,type:feature"

echo -e "${GREEN}✓ Phase 1 (MVP) issues created${NC}"

# Phase 2: Enhanced Features
echo -e "\n${BLUE}Creating Phase 2 (Enhanced Features) Issues...${NC}"

gh issue create --title "Implement Logistics Service" \
--body "## Description
Complete implementation of the Logistics Service with shipment tracking.

## Tasks
- [ ] Implement shipment creation and assignment
- [ ] Add transportation provider management
- [ ] Implement GPS tracking integration
- [ ] Add delivery route optimization
- [ ] Implement cold storage facility management
- [ ] Add storage booking functionality
- [ ] Implement delivery scheduling
- [ ] Add proof of delivery (POD) capture
- [ ] Implement delivery performance metrics
- [ ] Add failed delivery handling
- [ ] Implement return logistics management

## Service
logistics-service (Port: 8086)" \
--label "phase:enhanced,service:logistics,priority:medium,type:feature"

gh issue create --title "Implement Price Tracking Service" \
--body "## Description
Complete implementation of the Price Tracking Service with forecasting.

## Tasks
- [ ] Implement web scraping for government sites (TCB, DAM)
- [ ] Add historical price data storage
- [ ] Implement real-time price updates
- [ ] Add price trend analysis
- [ ] Implement price alerts for users
- [ ] Add comparative price analysis (district-wise)
- [ ] Implement price forecasting using ML models
- [ ] Add automated price data collection (daily)

## Service
price-tracking-service (Port: 8090)" \
--label "phase:enhanced,service:price-tracking,priority:medium,type:feature"

gh issue create --title "Implement Analytics Service" \
--body "## Description
Complete implementation of the Analytics Service with real-time metrics.

## Tasks
- [ ] Implement real-time dashboard metrics
- [ ] Add historical trend analysis
- [ ] Implement business intelligence reporting
- [ ] Add sales analytics (daily, weekly, monthly)
- [ ] Implement farmer performance metrics
- [ ] Add buyer behavior analysis
- [ ] Implement product popularity tracking
- [ ] Add regional sales comparison
- [ ] Implement revenue forecasting
- [ ] Add churn prediction
- [ ] Implement custom report generation
- [ ] Add data export (CSV, Excel, PDF)

## Service
analytics-service (Port: 8087)" \
--label "phase:enhanced,service:analytics,priority:medium,type:feature"

gh issue create --title "Develop Progressive Web App (PWA)" \
--body "## Description
Create a Progressive Web App for mobile users.

## Tasks
- [ ] Set up Angular Service Worker
- [ ] Implement offline-first strategy
- [ ] Add app manifest configuration
- [ ] Implement push notifications
- [ ] Add installation prompts
- [ ] Implement background sync
- [ ] Add IndexedDB for offline data
- [ ] Implement app shell architecture
- [ ] Add mobile-optimized UI
- [ ] Implement touch gestures
- [ ] Add camera integration for product photos

## Service
frontend (Angular)" \
--label "phase:enhanced,service:frontend,priority:high,type:feature"

gh issue create --title "Implement Rating and Review System" \
--body "## Description
Implement comprehensive rating and review functionality.

## Tasks
- [ ] Add rating submission for buyers
- [ ] Implement review submission for transactions
- [ ] Add rating display on profiles
- [ ] Implement review moderation
- [ ] Add helpful/not helpful voting
- [ ] Implement verified purchase badges
- [ ] Add photo upload to reviews
- [ ] Implement rating filters and sorting

## Service
user-service (Port: 8082)" \
--label "phase:enhanced,service:user,priority:medium,type:feature"

echo -e "${GREEN}✓ Phase 2 (Enhanced Features) issues created${NC}"

# Phase 3: Advanced Features
echo -e "\n${BLUE}Creating Phase 3 (Advanced Features) Issues...${NC}"

gh issue create --title "Implement ML-based Crop Disease Detection" \
--body "## Description
Implement crop disease detection using computer vision and deep learning.

## Tasks
- [ ] Train disease detection model (ResNet-50)
- [ ] Implement image preprocessing pipeline
- [ ] Add disease classification API
- [ ] Implement confidence scoring
- [ ] Add treatment recommendations
- [ ] Implement model versioning
- [ ] Add A/B testing for models
- [ ] Implement batch processing
- [ ] Add model performance monitoring

## Service
ml-service (Port: 8092)" \
--label "phase:advanced,service:ml,priority:medium,type:feature"

gh issue create --title "Implement Product Recommendation Engine" \
--body "## Description
Build a recommendation engine using collaborative and content-based filtering.

## Tasks
- [ ] Implement collaborative filtering
- [ ] Add content-based filtering
- [ ] Implement hybrid recommendation system
- [ ] Add user preference learning
- [ ] Implement real-time recommendations
- [ ] Add explanation for recommendations
- [ ] Implement A/B testing
- [ ] Add performance metrics tracking

## Service
ml-service (Port: 8092)" \
--label "phase:advanced,service:ml,priority:medium,type:feature"

gh issue create --title "Implement Micro-loan Marketplace" \
--body "## Description
Create a marketplace for farmers to access micro-loans.

## Tasks
- [ ] Implement loan application workflow
- [ ] Add lender registration and management
- [ ] Implement credit scoring for farmers
- [ ] Add loan approval workflow
- [ ] Implement repayment tracking
- [ ] Add interest calculation
- [ ] Implement loan history
- [ ] Add default management

## Service
payment-service (Port: 8085)" \
--label "phase:advanced,service:payment,priority:low,type:feature"

echo -e "${GREEN}✓ Phase 3 (Advanced Features) issues created${NC}"

# Infrastructure Issues
echo -e "\n${BLUE}Creating Infrastructure & DevOps Issues...${NC}"

gh issue create --title "Set up CI/CD Pipeline" \
--body "## Description
Configure automated build, test, and deployment pipeline.

## Tasks
- [ ] Set up GitHub Actions workflows
- [ ] Implement automated testing
- [ ] Add code quality checks (SonarQube)
- [ ] Implement security scanning
- [ ] Add Docker image building
- [ ] Implement staging deployment
- [ ] Add production deployment with approval
- [ ] Implement rollback mechanism" \
--label "phase:infra,priority:high,type:devops"

gh issue create --title "Set up Monitoring and Logging Infrastructure" \
--body "## Description
Implement comprehensive monitoring and logging for all services.

## Tasks
- [ ] Set up Prometheus for metrics collection
- [ ] Configure Grafana dashboards
- [ ] Implement AlertManager for alerting
- [ ] Set up ELK stack (Elasticsearch, Logstash, Kibana)
- [ ] Add distributed tracing (Jaeger)
- [ ] Implement log aggregation
- [ ] Add custom business metrics
- [ ] Configure alert rules" \
--label "phase:infra,priority:high,type:devops"

gh issue create --title "Set up Database Infrastructure" \
--body "## Description
Configure PostgreSQL, Redis, MongoDB, and TimescaleDB.

## Tasks
- [ ] Set up PostgreSQL with sharding
- [ ] Configure Redis cluster
- [ ] Set up MongoDB replica set
- [ ] Install TimescaleDB extension
- [ ] Configure database backups
- [ ] Implement replication
- [ ] Add connection pooling
- [ ] Set up monitoring for databases" \
--label "phase:infra,priority:high,type:devops"

gh issue create --title "Set up Kafka Cluster" \
--body "## Description
Configure Apache Kafka for event streaming.

## Tasks
- [ ] Set up Kafka cluster (3 brokers)
- [ ] Configure Kafka topics with partitioning
- [ ] Set up Schema Registry
- [ ] Implement Kafka Connect
- [ ] Add Kafka Streams for processing
- [ ] Configure monitoring
- [ ] Set up Kafka Manager UI
- [ ] Implement backup strategy" \
--label "phase:infra,priority:high,type:devops"

echo -e "${GREEN}✓ Infrastructure & DevOps issues created${NC}"

echo -e "\n${BLUE}========================================${NC}"
echo -e "${GREEN}All GitHub issues created successfully!${NC}"
echo -e "${BLUE}========================================${NC}"
echo -e "\nView your issues: ${YELLOW}gh issue list${NC}"
echo -e "View in browser: ${YELLOW}gh repo view --web${NC}"
