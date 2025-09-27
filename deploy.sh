#!/bin/bash

# AI Content Studio v3.0 - Production Deployment Script
# Deploys the 3-plan platform with dynamic pricing

echo "🚀 Deploying AI Content Studio v3.0..."
echo "📋 Features: 3 Simplified Plans + Dynamic Pricing"

# Stop existing containers
echo "🛑 Stopping existing containers..."
docker-compose -f docker-compose.prod.yml down

# Build and start services
echo "🔨 Building and starting services..."
docker-compose -f docker-compose.prod.yml up --build -d

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 30

# Health check
echo "🏥 Running health check..."
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Deployment successful!"
    echo "🌐 Application available at: http://localhost:8000"
    echo ""
    echo "📊 Platform Features:"
    echo "  • 3 Simplified Plans: Script, Video, Publishing"
    echo "  • Dynamic Pricing Slider"
    echo "  • Real AI Content Generation"
    echo "  • Social Media Publishing"
    echo "  • Payment Integration"
    echo ""
    echo "🎯 Test URLs:"
    echo "  • Homepage: http://localhost:8000"
    echo "  • Features: http://localhost:8000/features"
    echo "  • Pricing: http://localhost:8000/pricing"
    echo "  • ICP Builder: http://localhost:8000/icp-builder?plan=content"
    echo "  • Dashboard: http://localhost:8000/dashboard"
else
    echo "❌ Health check failed!"
    echo "📋 Checking logs..."
    docker-compose -f docker-compose.prod.yml logs app
    exit 1
fi