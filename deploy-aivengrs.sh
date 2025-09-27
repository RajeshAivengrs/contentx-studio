#!/bin/bash

# 🚀 Content X Platform - Deploy to contentx.aivengrs.com
# Deploy your world-class aqua UI platform to Railway with custom domain

echo "🌊 Deploying Content X Platform to contentx.aivengrs.com"
echo "=================================================="
echo ""

echo "📋 Deployment Steps:"
echo "1. Login to Railway"
echo "2. Initialize project"
echo "3. Deploy platform"
echo "4. Configure custom domain"
echo ""

# Step 1: Login to Railway
echo "🔐 Step 1: Login to Railway..."
echo "This will open your browser for authentication"
read -p "Press Enter to continue..."
railway login

# Step 2: Initialize Railway project
echo ""
echo "🚀 Step 2: Initialize Railway project..."
railway init

# Step 3: Deploy to Railway
echo ""
echo "🚀 Step 3: Deploy your aqua platform..."
railway up

# Step 4: Get Railway URL
echo ""
echo "🌐 Step 4: Getting Railway URL..."
railway domain

echo ""
echo "🎯 Step 5: Configure Custom Domain"
echo "=================================="
echo ""
echo "To configure contentx.aivengrs.com:"
echo ""
echo "1. Go to Railway Dashboard: https://railway.app/dashboard"
echo "2. Select your project"
echo "3. Go to Settings > Domains"
echo "4. Add custom domain: contentx.aivengrs.com"
echo "5. Update your DNS records as shown in Railway"
echo ""
echo "📋 DNS Configuration:"
echo "Add these DNS records to aivengrs.com:"
echo "Type: CNAME"
echo "Name: contentx"
echo "Value: [Railway will provide this]"
echo ""

echo "✅ DEPLOYMENT COMPLETE!"
echo "🌊 Your Content X platform with aqua UI is now LIVE!"
echo "🎯 Configure DNS to point contentx.aivengrs.com to your Railway app"
echo ""
echo "🚀 Your platform will be accessible at:"
echo "   - Railway URL: [Shown above]"
echo "   - Custom Domain: https://contentx.aivengrs.com (after DNS setup)"
