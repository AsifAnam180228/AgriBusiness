#!/bin/bash

# Script to create all microservices for AgriBusiness platform

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Creating Spring Boot Services...${NC}"

# Spring Boot services configuration
declare -A SPRING_SERVICES
SPRING_SERVICES=(
    ["user-service"]="8082:User profile management and verification"
    ["product-service"]="8083:Product catalog and inventory management"
    ["order-service"]="8084:Order lifecycle and saga orchestration"
    ["payment-service"]="8085:Payment processing and escrow management"
    ["logistics-service"]="8086:Shipment tracking and cold storage management"
    ["notification-service"]="8089:Multi-channel notification delivery"
    ["weather-service"]="8091:Weather forecasts and farming advice"
)

# Python FastAPI services configuration
declare -A PYTHON_SERVICES
PYTHON_SERVICES=(
    ["image-service"]="8088:Image processing and crop disease detection"
    ["price-tracking-service"]="8090:Market price tracking and forecasting"
    ["ml-service"]="8092:Machine learning models for predictions"
)

# Create Spring Boot services
for service in "${!SPRING_SERVICES[@]}"; do
    IFS=':' read -r port description <<< "${SPRING_SERVICES[$service]}"

    if [ -d "backend/$service" ]; then
        echo -e "${GREEN}✓ $service already exists${NC}"
        continue
    fi

    echo -e "${BLUE}Creating $service (Port: $port)...${NC}"

    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/controller"
    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/service"
    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/repository"
    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/model"
    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/dto"
    mkdir -p "backend/$service/src/main/java/com/agribusiness/${service//-/}/config"
    mkdir -p "backend/$service/src/main/resources"
    mkdir -p "backend/$service/src/test/java/com/agribusiness/${service//-/}"

    echo -e "${GREEN}✓ Created $service${NC}"
done

# Create Python FastAPI services
for service in "${!PYTHON_SERVICES[@]}"; do
    IFS=':' read -r port description <<< "${PYTHON_SERVICES[$service]}"

    if [ -d "backend/$service" ]; then
        echo -e "${GREEN}✓ $service already exists${NC}"
        continue
    fi

    echo -e "${BLUE}Creating $service (Port: $port)...${NC}"

    mkdir -p "backend/$service/app/api"
    mkdir -p "backend/$service/app/models"
    mkdir -p "backend/$service/app/services"
    mkdir -p "backend/$service/app/utils"
    mkdir -p "backend/$service/tests"

    echo -e "${GREEN}✓ Created $service${NC}"
done


echo -e "${GREEN}All services created successfully!${NC}"
