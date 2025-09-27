#!/bin/bash

# 🚀 Content X Platform - Railway Deployment Script
# Deploy world-class aqua UI platform to production

echo "🌊 Deploying Content X Platform with Aqua UI..."

# Install Railway CLI if not installed
if ! command -v railway &> /dev/null; then
    echo "📦 Installing Railway CLI..."
    npm install -g @railway/cli
fi

# Login to Railway
echo "🔐 Logging into Railway..."
railway login

# Initialize Railway project
echo "🚀 Initializing Railway project..."
railway init

# Set environment variables
echo "⚙️ Setting environment variables..."
railway variables set PORT=8000
railway variables set HOST=0.0.0.0
railway variables set DATABASE_URL=postgresql://user:password@localhost:5432/contentx_db
railway variables set REDIS_URL=redis://localhost:6379

# Deploy to Railway
echo "🚀 Deploying to Railway..."
railway up

# Get deployment URL
echo "🌐 Getting deployment URL..."
railway domain

echo "✅ Deployment complete!"
echo "🌊 Your Content X platform with aqua UI is now live!"
echo "🎯 Visit the URL above to see your stunning platform!"
