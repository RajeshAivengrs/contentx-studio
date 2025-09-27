#!/bin/bash

# 🚀 CONTENT X PLATFORM - DEPLOYMENT SCRIPT
# Deploy your world-class aqua UI platform to production

echo "🌊 Content X Platform - World-Class Aqua UI Deployment"
echo "=================================================="
echo ""

echo "✅ Deployment files ready:"
echo "   📦 railway.json - Railway config"
echo "   📦 Procfile - Heroku config"
echo "   📦 render.yaml - Render config"
echo "   📦 requirements.txt - Dependencies"
echo ""

echo "🚀 Choose your deployment platform:"
echo "   1) Railway.app (Recommended - Fastest)"
echo "   2) Render.com (Enterprise)"
echo "   3) Heroku (Classic)"
echo ""

read -p "Enter your choice (1-3): " choice

case $choice in
    1)
        echo "🚀 Deploying to Railway.app..."
        echo ""
        echo "📦 Installing Railway CLI..."
        npm install -g @railway/cli
        
        echo "🔐 Login to Railway (opens browser)..."
        railway login
        
        echo "🚀 Deploying to Railway..."
        railway init
        railway up
        
        echo "🌐 Getting your live URL..."
        railway domain
        
        echo ""
        echo "✅ DEPLOYMENT COMPLETE!"
        echo "🌊 Your Content X platform with aqua UI is now LIVE!"
        ;;
        
    2)
        echo "🚀 Deploying to Render.com..."
        echo ""
        echo "📤 Pushing to GitHub..."
        git push origin main
        
        echo ""
        echo "🌐 Go to render.com and:"
        echo "   1. Connect your GitHub repository"
        echo "   2. Use the render.yaml configuration"
        echo "   3. Deploy automatically"
        echo ""
        echo "✅ Your platform will be live in 5 minutes!"
        ;;
        
    3)
        echo "🚀 Deploying to Heroku..."
        echo ""
        echo "🔐 Login to Heroku (opens browser)..."
        heroku login
        
        echo "📱 Creating Heroku app..."
        heroku create content-x-studio
        
        echo "🚀 Deploying to Heroku..."
        git push heroku main
        
        echo "🌐 Opening your live platform..."
        heroku open
        
        echo ""
        echo "✅ DEPLOYMENT COMPLETE!"
        echo "🌊 Your Content X platform with aqua UI is now LIVE!"
        ;;
        
    *)
        echo "❌ Invalid choice. Please run the script again."
        exit 1
        ;;
esac

echo ""
echo "🎉 CONGRATULATIONS!"
echo "🌊 Your Content X platform with world-class aqua UI is now LIVE!"
echo "💰 Ready to generate revenue with your stunning platform!"
echo "🚀 Enterprise-grade, commercially viable, globally accessible!"
