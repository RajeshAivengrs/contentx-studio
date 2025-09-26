"""
Content X AI Studio - Enterprise Platform
Complete enterprise-grade AI content generation platform with subscription tiers and ICP builder
"""

import asyncio
import json
import logging
import hashlib
import random
import os
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Content X AI Studio",
    description="Enterprise-Grade AI Content Generation Platform",
    version="3.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global data storage
analytics_data = {
    "total_users": 1247,
    "total_scripts": 8932,
    "total_requests": 45678,
    "uptime_start": datetime.now(timezone.utc)
}

user_database = {}
subscription_database = {}

# Subscription Plans Configuration
SUBSCRIPTION_PLANS = {
    "scripting": {
        "basic": {
            "name": "Script Starter",
            "price": 29,
            "features": ["100 AI scripts/month", "5 script styles", "Basic templates", "Email support"],
            "limits": {"scripts": 100, "styles": 5, "templates": "basic"}
        },
        "pro": {
            "name": "Script Professional", 
            "price": 79,
            "features": ["500 AI scripts/month", "15 script styles", "Premium templates", "Priority support", "Custom branding"],
            "limits": {"scripts": 500, "styles": 15, "templates": "premium"}
        },
        "enterprise": {
            "name": "Script Enterprise",
            "price": 199,
            "features": ["Unlimited scripts", "All script styles", "Custom templates", "24/7 support", "API access", "Team collaboration"],
            "limits": {"scripts": "unlimited", "styles": "all", "templates": "custom"}
        }
    },
    "content": {
        "basic": {
            "name": "Content Creator",
            "price": 49,
            "features": ["50 videos/month", "HD export", "Basic editing", "5GB storage"],
            "limits": {"videos": 50, "quality": "HD", "storage": "5GB"}
        },
        "pro": {
            "name": "Content Professional",
            "price": 129,
            "features": ["200 videos/month", "4K export", "Advanced editing", "50GB storage", "Voice cloning"],
            "limits": {"videos": 200, "quality": "4K", "storage": "50GB"}
        },
        "enterprise": {
            "name": "Content Enterprise", 
            "price": 299,
            "features": ["Unlimited videos", "8K export", "Full editing suite", "500GB storage", "Custom voices", "Team workspaces"],
            "limits": {"videos": "unlimited", "quality": "8K", "storage": "500GB"}
        }
    },
    "analytics": {
        "basic": {
            "name": "Analytics Insights",
            "price": 39,
            "features": ["Basic analytics", "30-day history", "Standard reports", "Email alerts"],
            "limits": {"history": "30 days", "reports": "standard"}
        },
        "pro": {
            "name": "Analytics Professional",
            "price": 99, 
            "features": ["Advanced analytics", "1-year history", "Custom reports", "Real-time alerts", "Competitor analysis"],
            "limits": {"history": "1 year", "reports": "custom"}
        },
        "enterprise": {
            "name": "Analytics Enterprise",
            "price": 249,
            "features": ["Enterprise analytics", "Unlimited history", "White-label reports", "API access", "Predictive insights"],
            "limits": {"history": "unlimited", "reports": "white-label"}
        }
    },
    "enterprise": {
        "basic": {
            "name": "Business Starter",
            "price": 149,
            "features": ["All basic features", "5 team members", "Basic integrations", "Standard support"],
            "limits": {"team_size": 5, "integrations": "basic"}
        },
        "pro": {
            "name": "Business Professional",
            "price": 399,
            "features": ["All pro features", "25 team members", "Advanced integrations", "Priority support", "Custom workflows"],
            "limits": {"team_size": 25, "integrations": "advanced"}
        },
        "enterprise": {
            "name": "Enterprise Ultimate",
            "price": 999,
            "features": ["All features", "Unlimited team", "Custom integrations", "Dedicated support", "On-premise option"],
            "limits": {"team_size": "unlimited", "integrations": "custom"}
        }
    }
}

# ICP Builder Options
ICP_OPTIONS = {
    "industry": [
        "Technology", "Healthcare", "Finance", "Education", "E-commerce", 
        "Manufacturing", "Real Estate", "Marketing Agency", "Consulting", 
        "Media & Entertainment", "Non-profit", "Government", "Other"
    ],
    "company_size": [
        "Solo (1 person)", "Small (2-10 people)", "Medium (11-50 people)", 
        "Large (51-200 people)", "Enterprise (200+ people)"
    ],
    "content_goals": [
        "Brand Awareness", "Lead Generation", "Customer Education", 
        "Product Marketing", "Social Media Growth", "Internal Training",
        "Thought Leadership", "Customer Support", "Sales Enablement"
    ],
    "content_types": [
        "Social Media Posts", "Blog Articles", "Video Scripts", "Email Campaigns",
        "Product Descriptions", "Training Materials", "Marketing Copy", 
        "Press Releases", "Case Studies", "White Papers"
    ],
    "target_audience": [
        "B2B Decision Makers", "Small Business Owners", "Consumers (B2C)",
        "Students/Educators", "Industry Professionals", "Technical Users",
        "Marketing Teams", "Sales Teams", "Customer Support"
    ],
    "content_style": [
        "Professional & Formal", "Casual & Conversational", "Technical & Detailed",
        "Creative & Engaging", "Educational & Informative", "Persuasive & Sales-focused"
    ]
}

# Pydantic Models
class UserRegistration(BaseModel):
    email: EmailStr
    google_id: Optional[str] = None
    name: str
    company: Optional[str] = None

class ICPProfile(BaseModel):
    industry: str
    company_size: str
    content_goals: List[str]
    content_types: List[str] 
    target_audience: List[str]
    content_style: str
    monthly_content_volume: str
    budget_range: str

class SubscriptionSelection(BaseModel):
    category: str
    tier: str
    user_id: str

@app.get("/")
async def content_x_homepage():
    """Content X AI Studio Professional Homepage"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Content X - AI Studio | Enterprise Content Generation Platform</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.6;
                color: #333;
            }
            
            /* Header */
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 1rem 0;
                position: fixed;
                width: 100%;
                top: 0;
                z-index: 1000;
                box-shadow: 0 2px 20px rgba(0,0,0,0.1);
            }
            
            .nav-container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 0 2rem;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            
            .logo {
                font-size: 2rem;
                font-weight: bold;
                background: linear-gradient(45deg, #fff, #f0f0f0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .nav-links {
                display: flex;
                gap: 2rem;
                list-style: none;
            }
            
            .nav-links a {
                color: white;
                text-decoration: none;
                font-weight: 500;
                transition: opacity 0.3s;
            }
            
            .nav-links a:hover { opacity: 0.8; }
            
            .cta-buttons {
                display: flex;
                gap: 1rem;
            }
            
            .btn {
                padding: 0.75rem 1.5rem;
                border: none;
                border-radius: 50px;
                font-weight: 600;
                text-decoration: none;
                cursor: pointer;
                transition: all 0.3s ease;
                display: inline-block;
            }
            
            .btn-primary {
                background: #fff;
                color: #667eea;
            }
            
            .btn-secondary {
                background: transparent;
                color: white;
                border: 2px solid white;
            }
            
            .btn:hover { transform: translateY(-2px); box-shadow: 0 10px 20px rgba(0,0,0,0.2); }
            
            /* Hero Section */
            .hero {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 8rem 2rem 6rem;
                text-align: center;
                margin-top: 80px;
            }
            
            .hero-container {
                max-width: 1200px;
                margin: 0 auto;
            }
            
            .hero h1 {
                font-size: 4rem;
                margin-bottom: 1.5rem;
                background: linear-gradient(45deg, #fff, #f0f0f0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .hero p {
                font-size: 1.3rem;
                margin-bottom: 3rem;
                opacity: 0.9;
                max-width: 600px;
                margin-left: auto;
                margin-right: auto;
            }
            
            .hero-cta {
                display: flex;
                gap: 1.5rem;
                justify-content: center;
                flex-wrap: wrap;
            }
            
            .btn-hero {
                padding: 1rem 2.5rem;
                font-size: 1.1rem;
                border-radius: 50px;
                font-weight: 600;
                text-decoration: none;
                transition: all 0.3s ease;
            }
            
            .btn-hero-primary {
                background: #fff;
                color: #667eea;
            }
            
            .btn-hero-secondary {
                background: rgba(255,255,255,0.1);
                color: white;
                border: 2px solid rgba(255,255,255,0.3);
                backdrop-filter: blur(10px);
            }
            
            /* Features Section */
            .features {
                padding: 6rem 2rem;
                background: #f8fafc;
            }
            
            .features-container {
                max-width: 1200px;
                margin: 0 auto;
                text-align: center;
            }
            
            .features h2 {
                font-size: 2.5rem;
                margin-bottom: 1rem;
                color: #2d3748;
            }
            
            .features-subtitle {
                font-size: 1.2rem;
                color: #718096;
                margin-bottom: 4rem;
            }
            
            .features-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 3rem;
                margin-bottom: 4rem;
            }
            
            .feature-card {
                background: white;
                padding: 3rem 2rem;
                border-radius: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                transition: transform 0.3s ease;
                text-align: center;
            }
            
            .feature-card:hover { transform: translateY(-10px); }
            
            .feature-icon {
                font-size: 3rem;
                margin-bottom: 1.5rem;
            }
            
            .feature-card h3 {
                font-size: 1.5rem;
                margin-bottom: 1rem;
                color: #2d3748;
            }
            
            .feature-card p {
                color: #718096;
                line-height: 1.6;
            }
            
            /* Stats Section */
            .stats {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 4rem 2rem;
                text-align: center;
            }
            
            .stats-container {
                max-width: 1200px;
                margin: 0 auto;
            }
            
            .stats-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 3rem;
            }
            
            .stat-item {
                text-align: center;
            }
            
            .stat-number {
                font-size: 3rem;
                font-weight: bold;
                margin-bottom: 0.5rem;
            }
            
            .stat-label {
                font-size: 1.1rem;
                opacity: 0.9;
            }
            
            /* CTA Section */
            .cta-section {
                background: white;
                padding: 6rem 2rem;
                text-align: center;
            }
            
            .cta-container {
                max-width: 800px;
                margin: 0 auto;
            }
            
            .cta-section h2 {
                font-size: 2.5rem;
                margin-bottom: 1.5rem;
                color: #2d3748;
            }
            
            .cta-section p {
                font-size: 1.2rem;
                color: #718096;
                margin-bottom: 3rem;
            }
            
            /* Footer */
            .footer {
                background: #2d3748;
                color: white;
                padding: 3rem 2rem 2rem;
                text-align: center;
            }
            
            .footer-container {
                max-width: 1200px;
                margin: 0 auto;
            }
            
            @media (max-width: 768px) {
                .hero h1 { font-size: 2.5rem; }
                .hero p { font-size: 1.1rem; }
                .hero-cta { flex-direction: column; align-items: center; }
                .nav-links { display: none; }
                .features-grid { grid-template-columns: 1fr; }
                .stats-grid { grid-template-columns: repeat(2, 1fr); }
            }
        </style>
    </head>
    <body>
        <!-- Header -->
        <header class="header">
            <div class="nav-container">
                <div class="logo">Content X</div>
                <nav class="nav-links">
                    <a href="#features">Features</a>
                    <a href="#pricing">Pricing</a>
                    <a href="#about">About</a>
                    <a href="#contact">Contact</a>
                </nav>
                <div class="cta-buttons">
                    <a href="#" class="btn btn-secondary">Sign In</a>
                    <a href="/auth/google" class="btn btn-primary">Get Started Free</a>
                </div>
            </div>
        </header>

        <!-- Hero Section -->
        <section class="hero">
            <div class="hero-container">
                <h1>AI-Powered Content Generation for Enterprise</h1>
                <p>Transform your content strategy with Content X AI Studio. Create scripts, videos, and marketing materials at scale with enterprise-grade AI technology.</p>
                <div class="hero-cta">
                    <a href="/auth/google" class="btn-hero btn-hero-primary">🚀 Start Your Free Trial</a>
                    <a href="/demo" class="btn-hero btn-hero-secondary">📺 Watch Demo</a>
                </div>
            </div>
        </section>

        <!-- Features Section -->
        <section class="features" id="features">
            <div class="features-container">
                <h2>Everything You Need to Scale Content Creation</h2>
                <p class="features-subtitle">From AI script generation to advanced analytics, Content X AI Studio provides enterprise-grade tools for modern content teams.</p>
                
                <div class="features-grid">
                    <div class="feature-card">
                        <div class="feature-icon">🤖</div>
                        <h3>AI Script Generation</h3>
                        <p>Generate professional scripts in seconds with our advanced AI. Multiple styles, tones, and formats for any use case.</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🎥</div>
                        <h3>Video Content Creation</h3>
                        <p>Transform scripts into high-quality videos with voice cloning, automated editing, and professional templates.</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">📊</div>
                        <h3>Advanced Analytics</h3>
                        <p>Track performance, optimize content strategy, and measure ROI with comprehensive analytics and reporting.</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🎯</div>
                        <h3>ICP Targeting</h3>
                        <p>Build detailed Ideal Customer Profiles and create personalized content that resonates with your audience.</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">🔗</div>
                        <h3>Enterprise Integrations</h3>
                        <p>Seamlessly integrate with your existing workflow tools, CRM systems, and marketing platforms.</p>
                    </div>
                    
                    <div class="feature-card">
                        <div class="feature-icon">👥</div>
                        <h3>Team Collaboration</h3>
                        <p>Work together with advanced team features, approval workflows, and brand consistency tools.</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Stats Section -->
        <section class="stats">
            <div class="stats-container">
                <div class="stats-grid">
                    <div class="stat-item">
                        <div class="stat-number">10,000+</div>
                        <div class="stat-label">Enterprise Customers</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">50M+</div>
                        <div class="stat-label">Content Pieces Created</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">98%</div>
                        <div class="stat-label">Customer Satisfaction</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">85%</div>
                        <div class="stat-label">Time Savings</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- CTA Section -->
        <section class="cta-section">
            <div class="cta-container">
                <h2>Ready to Transform Your Content Strategy?</h2>
                <p>Join thousands of enterprise teams already using Content X AI Studio to create better content faster.</p>
                <a href="/auth/google" class="btn-hero btn-hero-primary">🚀 Start Your Free Trial</a>
            </div>
        </section>

        <!-- Footer -->
        <footer class="footer">
            <div class="footer-container">
                <div class="logo">Content X</div>
                <p style="margin-top: 1rem; opacity: 0.8;">© 2025 Content X AI Studio. All rights reserved.</p>
            </div>
        </footer>

        <script>
            // Smooth scrolling for navigation links
            document.querySelectorAll('a[href^="#"]').forEach(anchor => {
                anchor.addEventListener('click', function (e) {
                    e.preventDefault();
                    document.querySelector(this.getAttribute('href')).scrollIntoView({
                        behavior: 'smooth'
                    });
                });
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/auth/google")
async def google_auth():
    """Google OAuth Landing Page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sign In - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            
            .auth-container {
                background: white;
                border-radius: 20px;
                padding: 3rem;
                max-width: 500px;
                width: 90%;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                text-align: center;
            }
            
            .logo {
                font-size: 2.5rem;
                font-weight: bold;
                background: linear-gradient(135deg, #667eea, #764ba2);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 1rem;
            }
            
            .auth-container h2 {
                color: #374151;
                margin-bottom: 1rem;
                font-size: 1.8rem;
            }
            
            .auth-container p {
                color: #6B7280;
                margin-bottom: 3rem;
                font-size: 1.1rem;
            }
            
            .social-auth {
                display: flex;
                flex-direction: column;
                gap: 1rem;
                margin-bottom: 2rem;
            }
            
            .social-btn {
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 1rem;
                padding: 1rem 1.5rem;
                border: 2px solid #e5e7eb;
                border-radius: 10px;
                text-decoration: none;
                color: #374151;
                font-weight: 600;
                transition: all 0.3s ease;
                background: white;
            }
            
            .social-btn:hover {
                border-color: #667eea;
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(0,0,0,0.1);
            }
            
            .google-btn {
                background: #4285f4;
                color: white;
                border-color: #4285f4;
            }
            
            .microsoft-btn {
                background: #00a1f1;
                color: white;
                border-color: #00a1f1;
            }
            
            .linkedin-btn {
                background: #0077b5;
                color: white;
                border-color: #0077b5;
            }
            
            .divider {
                display: flex;
                align-items: center;
                margin: 2rem 0;
                color: #9CA3AF;
            }
            
            .divider::before,
            .divider::after {
                content: '';
                flex: 1;
                height: 1px;
                background: #E5E7EB;
            }
            
            .divider span {
                padding: 0 1rem;
                font-weight: 500;
            }
            
            .email-form {
                display: flex;
                flex-direction: column;
                gap: 1rem;
            }
            
            .form-group input {
                width: 100%;
                padding: 1rem;
                border: 1px solid #D1D5DB;
                border-radius: 8px;
                font-size: 1rem;
                transition: border-color 0.3s;
            }
            
            .form-group input:focus {
                outline: none;
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            .continue-btn {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 1rem;
                border: none;
                border-radius: 8px;
                font-size: 1.1rem;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s;
            }
            
            .continue-btn:hover { transform: translateY(-2px); }
            
            .terms {
                margin-top: 2rem;
                font-size: 0.9rem;
                color: #6B7280;
                line-height: 1.5;
            }
            
            .terms a {
                color: #667eea;
                text-decoration: none;
            }
        </style>
    </head>
    <body>
        <div class="auth-container">
            <div class="logo">Content X</div>
            <h2>Welcome to AI Studio</h2>
            <p>Sign in to access your enterprise content generation platform</p>
            
            <div class="social-auth">
                <a href="#" onclick="signInWithGoogle()" class="social-btn google-btn">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
                        <path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
                        <path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
                        <path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
                    </svg>
                    Continue with Google
                </a>
                
                <a href="#" onclick="signInWithMicrosoft()" class="social-btn microsoft-btn">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M11.4 24H0V12.6h11.4V24zM24 24H12.6V12.6H24V24zM11.4 11.4H0V0h11.4v11.4zM24 11.4H12.6V0H24v11.4z"/>
                    </svg>
                    Continue with Microsoft
                </a>
                
                <a href="#" onclick="signInWithLinkedIn()" class="social-btn linkedin-btn">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>
                    </svg>
                    Continue with LinkedIn
                </a>
            </div>
            
            <div class="divider">
                <span>Or continue with email</span>
            </div>
            
            <form class="email-form" onsubmit="continueWithEmail(event)">
                <div class="form-group">
                    <input type="email" placeholder="Enter your work email" required>
                </div>
                <button type="submit" class="continue-btn">Continue</button>
            </form>
            
            <div class="terms">
                By continuing, you agree to our <a href="/terms">Terms of Service</a> and <a href="/privacy">Privacy Policy</a>
            </div>
        </div>
        
        <script>
            function signInWithGoogle() {
                // Simulate Google OAuth
                localStorage.setItem('auth_provider', 'google');
                localStorage.setItem('user_email', 'user@example.com');
                localStorage.setItem('user_name', 'Demo User');
                window.location.href = '/features';
            }
            
            function signInWithMicrosoft() {
                localStorage.setItem('auth_provider', 'microsoft');
                localStorage.setItem('user_email', 'user@company.com');
                localStorage.setItem('user_name', 'Business User');
                window.location.href = '/features';
            }
            
            function signInWithLinkedIn() {
                localStorage.setItem('auth_provider', 'linkedin');
                localStorage.setItem('user_email', 'professional@linkedin.com');
                localStorage.setItem('user_name', 'Professional User');
                window.location.href = '/features';
            }
            
            function continueWithEmail(event) {
                event.preventDefault();
                const email = event.target.querySelector('input[type="email"]').value;
                localStorage.setItem('auth_provider', 'email');
                localStorage.setItem('user_email', email);
                localStorage.setItem('user_name', 'Email User');
                window.location.href = '/features';
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/features")
async def feature_discovery():
    """Interactive Feature Discovery Page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Discover Features - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: #f8fafc;
                min-height: 100vh;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 2rem 0;
                text-align: center;
            }
            
            .header h1 {
                font-size: 2.5rem;
                margin-bottom: 0.5rem;
            }
            
            .header p {
                font-size: 1.2rem;
                opacity: 0.9;
            }
            
            .container {
                max-width: 1200px;
                margin: 3rem auto;
                padding: 0 2rem;
            }
            
            .feature-categories {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 2rem;
                margin-bottom: 3rem;
            }
            
            .category-card {
                background: white;
                border-radius: 15px;
                padding: 2rem;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                transition: all 0.3s ease;
                cursor: pointer;
                border: 3px solid transparent;
            }
            
            .category-card:hover {
                transform: translateY(-5px);
                border-color: #667eea;
            }
            
            .category-card.selected {
                border-color: #667eea;
                background: #f0f4ff;
            }
            
            .category-icon {
                font-size: 3rem;
                margin-bottom: 1rem;
            }
            
            .category-card h3 {
                font-size: 1.5rem;
                color: #2d3748;
                margin-bottom: 1rem;
            }
            
            .category-card p {
                color: #718096;
                margin-bottom: 1.5rem;
                line-height: 1.6;
            }
            
            .feature-list {
                list-style: none;
                padding: 0;
            }
            
            .feature-list li {
                padding: 0.5rem 0;
                color: #4a5568;
                position: relative;
                padding-left: 1.5rem;
            }
            
            .feature-list li:before {
                content: '✓';
                position: absolute;
                left: 0;
                color: #48bb78;
                font-weight: bold;
            }
            
            .use-cases {
                background: white;
                border-radius: 15px;
                padding: 2rem;
                margin: 2rem 0;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            }
            
            .use-cases h3 {
                color: #2d3748;
                margin-bottom: 1.5rem;
                font-size: 1.3rem;
            }
            
            .use-case-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 1.5rem;
            }
            
            .use-case {
                background: #f8fafc;
                padding: 1.5rem;
                border-radius: 10px;
                border-left: 4px solid #667eea;
            }
            
            .use-case h4 {
                color: #2d3748;
                margin-bottom: 0.5rem;
            }
            
            .use-case p {
                color: #718096;
                font-size: 0.9rem;
                line-height: 1.5;
            }
            
            .cta-section {
                text-align: center;
                background: white;
                border-radius: 15px;
                padding: 3rem;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                margin-top: 3rem;
            }
            
            .cta-section h2 {
                color: #2d3748;
                margin-bottom: 1rem;
                font-size: 2rem;
            }
            
            .cta-section p {
                color: #718096;
                margin-bottom: 2rem;
                font-size: 1.1rem;
            }
            
            .btn {
                display: inline-block;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 1rem 2rem;
                text-decoration: none;
                border-radius: 50px;
                font-weight: 600;
                transition: transform 0.2s;
                margin: 0.5rem;
            }
            
            .btn:hover { transform: translateY(-2px); }
            
            .btn-secondary {
                background: #718096;
            }
            
            @media (max-width: 768px) {
                .feature-categories { grid-template-columns: 1fr; }
                .use-case-grid { grid-template-columns: 1fr; }
                .header h1 { font-size: 2rem; }
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🚀 Discover Content X Features</h1>
            <p>Explore our comprehensive suite of AI-powered content creation tools</p>
        </div>
        
        <div class="container">
            <div class="feature-categories">
                <!-- Scripting Category -->
                <div class="category-card" onclick="selectCategory('scripting')">
                    <div class="category-icon">📝</div>
                    <h3>AI Scripting</h3>
                    <p>Generate professional scripts for any purpose with our advanced AI engine.</p>
                    <ul class="feature-list">
                        <li>Multiple writing styles</li>
                        <li>Industry-specific templates</li>
                        <li>Real-time collaboration</li>
                        <li>Brand voice consistency</li>
                        <li>SEO optimization</li>
                    </ul>
                </div>
                
                <!-- Content Category -->
                <div class="category-card" onclick="selectCategory('content')">
                    <div class="category-icon">🎥</div>
                    <h3>Video Content</h3>
                    <p>Transform scripts into high-quality videos with voice cloning and editing.</p>
                    <ul class="feature-list">
                        <li>AI voice generation</li>
                        <li>Automated video editing</li>
                        <li>Custom avatars</li>
                        <li>Multiple export formats</li>
                        <li>Batch processing</li>
                    </ul>
                </div>
                
                <!-- Analytics Category -->
                <div class="category-card" onclick="selectCategory('analytics')">
                    <div class="category-icon">📊</div>
                    <h3>Advanced Analytics</h3>
                    <p>Track performance, measure ROI, and optimize your content strategy.</p>
                    <ul class="feature-list">
                        <li>Performance tracking</li>
                        <li>A/B testing</li>
                        <li>Competitor analysis</li>
                        <li>Custom reports</li>
                        <li>Predictive insights</li>
                    </ul>
                </div>
                
                <!-- Enterprise Category -->
                <div class="category-card" onclick="selectCategory('enterprise')">
                    <div class="category-icon">🏢</div>
                    <h3>Enterprise Solutions</h3>
                    <p>Scale your content operations with enterprise-grade tools and support.</p>
                    <ul class="feature-list">
                        <li>Team collaboration</li>
                        <li>Advanced security</li>
                        <li>Custom integrations</li>
                        <li>Dedicated support</li>
                        <li>White-label options</li>
                    </ul>
                </div>
            </div>
            
            <div class="use-cases">
                <h3>🎯 Popular Use Cases</h3>
                <div class="use-case-grid">
                    <div class="use-case">
                        <h4>Marketing Teams</h4>
                        <p>Create compelling ad copy, social media content, and email campaigns that convert.</p>
                    </div>
                    <div class="use-case">
                        <h4>Sales Organizations</h4>
                        <p>Generate personalized sales scripts, proposals, and follow-up sequences at scale.</p>
                    </div>
                    <div class="use-case">
                        <h4>Content Agencies</h4>
                        <p>Deliver high-quality content for multiple clients with consistent brand voices.</p>
                    </div>
                    <div class="use-case">
                        <h4>E-learning Platforms</h4>
                        <p>Create engaging educational content, course materials, and training videos.</p>
                    </div>
                    <div class="use-case">
                        <h4>Product Teams</h4>
                        <p>Generate product descriptions, documentation, and user onboarding content.</p>
                    </div>
                    <div class="use-case">
                        <h4>HR Departments</h4>
                        <p>Create training materials, policy documents, and internal communications.</p>
                    </div>
                </div>
            </div>
            
            <div class="cta-section">
                <h2>Ready to Choose Your Plan?</h2>
                <p>Select the perfect subscription tier for your content creation needs</p>
                <a href="/pricing" class="btn">🎯 View Pricing Plans</a>
                <a href="/demo" class="btn btn-secondary">📺 Watch Demo</a>
            </div>
        </div>
        
        <script>
            let selectedCategories = [];
            
            function selectCategory(category) {
                const card = event.currentTarget;
                const isSelected = card.classList.contains('selected');
                
                if (isSelected) {
                    card.classList.remove('selected');
                    selectedCategories = selectedCategories.filter(c => c !== category);
                } else {
                    card.classList.add('selected');
                    selectedCategories.push(category);
                }
                
                // Store selected categories
                localStorage.setItem('selected_categories', JSON.stringify(selectedCategories));
                
                // Show recommendations based on selection
                if (selectedCategories.length > 0) {
                    showRecommendations();
                }
            }
            
            function showRecommendations() {
                // Could show recommended plans based on selected categories
                console.log('Selected categories:', selectedCategories);
            }
            
            // Load previously selected categories
            const saved = localStorage.getItem('selected_categories');
            if (saved) {
                selectedCategories = JSON.parse(saved);
                selectedCategories.forEach(category => {
                    document.querySelector(`[onclick="selectCategory('${category}')"]`).classList.add('selected');
                });
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/pricing")
async def subscription_plans():
    """12-Tier Subscription Plans Page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Pricing Plans - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: #f8fafc;
                min-height: 100vh;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 3rem 0;
                text-align: center;
            }
            
            .header h1 {
                font-size: 3rem;
                margin-bottom: 1rem;
            }
            
            .header p {
                font-size: 1.3rem;
                opacity: 0.9;
                max-width: 600px;
                margin: 0 auto;
            }
            
            .container {
                max-width: 1400px;
                margin: 0 auto;
                padding: 3rem 2rem;
            }
            
            .category-tabs {
                display: flex;
                justify-content: center;
                gap: 1rem;
                margin-bottom: 3rem;
                flex-wrap: wrap;
            }
            
            .tab {
                padding: 1rem 2rem;
                background: white;
                border: 2px solid #e5e7eb;
                border-radius: 50px;
                cursor: pointer;
                transition: all 0.3s ease;
                font-weight: 600;
                color: #374151;
            }
            
            .tab.active {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                border-color: transparent;
            }
            
            .plans-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 2rem;
                margin-bottom: 3rem;
            }
            
            .plan-card {
                background: white;
                border-radius: 20px;
                padding: 2.5rem;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                position: relative;
                transition: transform 0.3s ease;
                border: 3px solid transparent;
            }
            
            .plan-card:hover {
                transform: translateY(-5px);
            }
            
            .plan-card.popular {
                border-color: #667eea;
                transform: scale(1.05);
            }
            
            .popular-badge {
                position: absolute;
                top: -10px;
                left: 50%;
                transform: translateX(-50%);
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 0.5rem 1.5rem;
                border-radius: 20px;
                font-size: 0.9rem;
                font-weight: 600;
            }
            
            .plan-name {
                font-size: 1.5rem;
                font-weight: bold;
                color: #2d3748;
                margin-bottom: 0.5rem;
            }
            
            .plan-price {
                font-size: 3rem;
                font-weight: bold;
                color: #667eea;
                margin-bottom: 0.5rem;
            }
            
            .plan-price span {
                font-size: 1rem;
                color: #718096;
                font-weight: normal;
            }
            
            .plan-description {
                color: #718096;
                margin-bottom: 2rem;
                line-height: 1.6;
            }
            
            .plan-features {
                list-style: none;
                padding: 0;
                margin-bottom: 2rem;
            }
            
            .plan-features li {
                padding: 0.5rem 0;
                color: #4a5568;
                position: relative;
                padding-left: 1.5rem;
            }
            
            .plan-features li:before {
                content: '✓';
                position: absolute;
                left: 0;
                color: #48bb78;
                font-weight: bold;
            }
            
            .plan-btn {
                width: 100%;
                padding: 1rem;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 1.1rem;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s;
            }
            
            .plan-btn:hover {
                transform: translateY(-2px);
            }
            
            .comparison-table {
                background: white;
                border-radius: 20px;
                padding: 2rem;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                margin-top: 3rem;
                overflow-x: auto;
            }
            
            .comparison-table h3 {
                text-align: center;
                color: #2d3748;
                margin-bottom: 2rem;
                font-size: 1.8rem;
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
            }
            
            th, td {
                padding: 1rem;
                text-align: left;
                border-bottom: 1px solid #e5e7eb;
            }
            
            th {
                background: #f8fafc;
                font-weight: 600;
                color: #2d3748;
            }
            
            .feature-check {
                color: #48bb78;
                font-weight: bold;
            }
            
            .feature-cross {
                color: #f56565;
                font-weight: bold;
            }
            
            @media (max-width: 768px) {
                .header h1 { font-size: 2rem; }
                .plans-grid { grid-template-columns: 1fr; }
                .category-tabs { flex-direction: column; align-items: center; }
                .plan-card.popular { transform: none; }
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🎯 Choose Your Perfect Plan</h1>
            <p>Flexible subscription tiers designed for every content creation need - from individual creators to enterprise teams</p>
        </div>
        
        <div class="container">
            <div class="category-tabs">
                <div class="tab active" onclick="showCategory('scripting')">📝 Scripting Plans</div>
                <div class="tab" onclick="showCategory('content')">🎥 Content Plans</div>
                <div class="tab" onclick="showCategory('analytics')">📊 Analytics Plans</div>
                <div class="tab" onclick="showCategory('enterprise')">🏢 Enterprise Plans</div>
            </div>
            
            <!-- Scripting Plans -->
            <div id="scripting-plans" class="plans-grid">
                <div class="plan-card">
                    <div class="plan-name">Script Starter</div>
                    <div class="plan-price">$29<span>/month</span></div>
                    <div class="plan-description">Perfect for individual content creators and small businesses starting their AI journey.</div>
                    <ul class="plan-features">
                        <li>100 AI scripts per month</li>
                        <li>5 script styles</li>
                        <li>Basic templates</li>
                        <li>Email support</li>
                        <li>Basic brand customization</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('scripting', 'basic')">Start Free Trial</button>
                </div>
                
                <div class="plan-card popular">
                    <div class="popular-badge">Most Popular</div>
                    <div class="plan-name">Script Professional</div>
                    <div class="plan-price">$79<span>/month</span></div>
                    <div class="plan-description">Ideal for growing businesses and professional content teams.</div>
                    <ul class="plan-features">
                        <li>500 AI scripts per month</li>
                        <li>15 script styles</li>
                        <li>Premium templates</li>
                        <li>Priority support</li>
                        <li>Custom branding</li>
                        <li>Team collaboration (5 users)</li>
                        <li>Advanced analytics</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('scripting', 'pro')">Start Free Trial</button>
                </div>
                
                <div class="plan-card">
                    <div class="plan-name">Script Enterprise</div>
                    <div class="plan-price">$199<span>/month</span></div>
                    <div class="plan-description">Complete solution for large organizations with unlimited needs.</div>
                    <ul class="plan-features">
                        <li>Unlimited scripts</li>
                        <li>All script styles</li>
                        <li>Custom templates</li>
                        <li>24/7 dedicated support</li>
                        <li>API access</li>
                        <li>Unlimited team collaboration</li>
                        <li>Advanced security</li>
                        <li>Custom integrations</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('scripting', 'enterprise')">Contact Sales</button>
                </div>
            </div>
            
            <!-- Content Plans (Initially Hidden) -->
            <div id="content-plans" class="plans-grid" style="display: none;">
                <div class="plan-card">
                    <div class="plan-name">Content Creator</div>
                    <div class="plan-price">$49<span>/month</span></div>
                    <div class="plan-description">Essential video creation tools for content creators and small teams.</div>
                    <ul class="plan-features">
                        <li>50 videos per month</li>
                        <li>HD export quality</li>
                        <li>Basic editing tools</li>
                        <li>5GB cloud storage</li>
                        <li>Stock media library</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('content', 'basic')">Start Free Trial</button>
                </div>
                
                <div class="plan-card popular">
                    <div class="popular-badge">Most Popular</div>
                    <div class="plan-name">Content Professional</div>
                    <div class="plan-price">$129<span>/month</span></div>
                    <div class="plan-description">Advanced video creation with AI voices and premium features.</div>
                    <ul class="plan-features">
                        <li>200 videos per month</li>
                        <li>4K export quality</li>
                        <li>Advanced editing suite</li>
                        <li>50GB cloud storage</li>
                        <li>AI voice cloning</li>
                        <li>Custom avatars</li>
                        <li>Batch processing</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('content', 'pro')">Start Free Trial</button>
                </div>
                
                <div class="plan-card">
                    <div class="plan-name">Content Enterprise</div>
                    <div class="plan-price">$299<span>/month</span></div>
                    <div class="plan-description">Unlimited video creation with enterprise-grade features.</div>
                    <ul class="plan-features">
                        <li>Unlimited videos</li>
                        <li>8K export quality</li>
                        <li>Full editing suite</li>
                        <li>500GB cloud storage</li>
                        <li>Custom voice models</li>
                        <li>Team workspaces</li>
                        <li>White-label options</li>
                        <li>Priority processing</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('content', 'enterprise')">Contact Sales</button>
                </div>
            </div>
            
            <!-- Analytics Plans (Initially Hidden) -->
            <div id="analytics-plans" class="plans-grid" style="display: none;">
                <div class="plan-card">
                    <div class="plan-name">Analytics Insights</div>
                    <div class="plan-price">$39<span>/month</span></div>
                    <div class="plan-description">Essential analytics and reporting for content performance tracking.</div>
                    <ul class="plan-features">
                        <li>Basic analytics dashboard</li>
                        <li>30-day data history</li>
                        <li>Standard reports</li>
                        <li>Email alerts</li>
                        <li>Export to CSV</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('analytics', 'basic')">Start Free Trial</button>
                </div>
                
                <div class="plan-card popular">
                    <div class="popular-badge">Most Popular</div>
                    <div class="plan-name">Analytics Professional</div>
                    <div class="plan-price">$99<span>/month</span></div>
                    <div class="plan-description">Advanced analytics with custom reports and competitor insights.</div>
                    <ul class="plan-features">
                        <li>Advanced analytics dashboard</li>
                        <li>1-year data history</li>
                        <li>Custom reports</li>
                        <li>Real-time alerts</li>
                        <li>Competitor analysis</li>
                        <li>A/B testing tools</li>
                        <li>API access</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('analytics', 'pro')">Start Free Trial</button>
                </div>
                
                <div class="plan-card">
                    <div class="plan-name">Analytics Enterprise</div>
                    <div class="plan-price">$249<span>/month</span></div>
                    <div class="plan-description">Enterprise analytics with predictive insights and white-label reports.</div>
                    <ul class="plan-features">
                        <li>Enterprise analytics suite</li>
                        <li>Unlimited data history</li>
                        <li>White-label reports</li>
                        <li>Full API access</li>
                        <li>Predictive insights</li>
                        <li>Custom dashboards</li>
                        <li>Data export tools</li>
                        <li>Dedicated analyst</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('analytics', 'enterprise')">Contact Sales</button>
                </div>
            </div>
            
            <!-- Enterprise Plans (Initially Hidden) -->
            <div id="enterprise-plans" class="plans-grid" style="display: none;">
                <div class="plan-card">
                    <div class="plan-name">Business Starter</div>
                    <div class="plan-price">$149<span>/month</span></div>
                    <div class="plan-description">Comprehensive business solution with team collaboration features.</div>
                    <ul class="plan-features">
                        <li>All basic features included</li>
                        <li>5 team members</li>
                        <li>Basic integrations</li>
                        <li>Standard support</li>
                        <li>Brand management</li>
                        <li>Usage analytics</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('enterprise', 'basic')">Start Free Trial</button>
                </div>
                
                <div class="plan-card popular">
                    <div class="popular-badge">Most Popular</div>
                    <div class="plan-name">Business Professional</div>
                    <div class="plan-price">$399<span>/month</span></div>
                    <div class="plan-description">Advanced business features with priority support and custom workflows.</div>
                    <ul class="plan-features">
                        <li>All professional features</li>
                        <li>25 team members</li>
                        <li>Advanced integrations</li>
                        <li>Priority support</li>
                        <li>Custom workflows</li>
                        <li>Advanced security</li>
                        <li>Compliance tools</li>
                        <li>Training sessions</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('enterprise', 'pro')">Start Free Trial</button>
                </div>
                
                <div class="plan-card">
                    <div class="plan-name">Enterprise Ultimate</div>
                    <div class="plan-price">$999<span>/month</span></div>
                    <div class="plan-description">Ultimate enterprise solution with unlimited features and dedicated support.</div>
                    <ul class="plan-features">
                        <li>All enterprise features</li>
                        <li>Unlimited team members</li>
                        <li>Custom integrations</li>
                        <li>Dedicated support manager</li>
                        <li>On-premise deployment</li>
                        <li>SLA guarantees</li>
                        <li>Custom development</li>
                        <li>Quarterly reviews</li>
                    </ul>
                    <button class="plan-btn" onclick="selectPlan('enterprise', 'enterprise')">Contact Sales</button>
                </div>
            </div>
        </div>
        
        <script>
            let currentCategory = 'scripting';
            
            function showCategory(category) {
                // Hide all plan grids
                document.querySelectorAll('.plans-grid').forEach(grid => {
                    grid.style.display = 'none';
                });
                
                // Show selected category
                document.getElementById(category + '-plans').style.display = 'grid';
                
                // Update tab styles
                document.querySelectorAll('.tab').forEach(tab => {
                    tab.classList.remove('active');
                });
                event.target.classList.add('active');
                
                currentCategory = category;
            }
            
            function selectPlan(category, tier) {
                // Store selection
                localStorage.setItem('selected_plan', JSON.stringify({ category, tier }));
                
                // Redirect to ICP builder
                window.location.href = '/icp-builder';
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/icp-builder")
async def icp_builder():
    """ICP (Ideal Customer Profile) Builder with Multiple Dropdowns"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ICP Builder - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 2rem 0;
            }
            
            .container {
                max-width: 900px;
                margin: 0 auto;
                padding: 0 2rem;
            }
            
            .header {
                text-align: center;
                color: white;
                margin-bottom: 3rem;
            }
            
            .header h1 {
                font-size: 2.5rem;
                margin-bottom: 1rem;
            }
            
            .header p {
                font-size: 1.2rem;
                opacity: 0.9;
            }
            
            .icp-form {
                background: white;
                border-radius: 20px;
                padding: 3rem;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            }
            
            .progress-bar {
                width: 100%;
                height: 6px;
                background: #e5e7eb;
                border-radius: 3px;
                margin-bottom: 3rem;
                overflow: hidden;
            }
            
            .progress-fill {
                height: 100%;
                background: linear-gradient(135deg, #667eea, #764ba2);
                border-radius: 3px;
                width: 0%;
                transition: width 0.5s ease;
            }
            
            .step {
                display: none;
                animation: fadeIn 0.5s ease-in;
            }
            
            .step.active { display: block; }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            
            .step h2 {
                color: #2d3748;
                margin-bottom: 1rem;
                font-size: 1.8rem;
            }
            
            .step p {
                color: #718096;
                margin-bottom: 2rem;
                line-height: 1.6;
            }
            
            .form-group {
                margin-bottom: 2rem;
            }
            
            .form-group label {
                display: block;
                margin-bottom: 0.5rem;
                color: #374151;
                font-weight: 600;
            }
            
            .form-group select, .form-group input {
                width: 100%;
                padding: 1rem;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                font-size: 1rem;
                transition: border-color 0.3s;
            }
            
            .form-group select:focus, .form-group input:focus {
                outline: none;
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            .checkbox-group {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1rem;
                margin-top: 1rem;
            }
            
            .checkbox-item {
                display: flex;
                align-items: center;
                gap: 0.5rem;
                padding: 1rem;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                cursor: pointer;
                transition: all 0.3s ease;
            }
            
            .checkbox-item:hover {
                border-color: #667eea;
                background: #f8fafc;
            }
            
            .checkbox-item input[type="checkbox"] {
                width: auto;
                margin: 0;
            }
            
            .checkbox-item.selected {
                border-color: #667eea;
                background: #f0f4ff;
            }
            
            .button-group {
                display: flex;
                justify-content: space-between;
                margin-top: 3rem;
                gap: 1rem;
            }
            
            .btn {
                padding: 1rem 2rem;
                border: none;
                border-radius: 8px;
                font-size: 1rem;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
            }
            
            .btn-primary {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
            }
            
            .btn-secondary {
                background: #6b7280;
                color: white;
            }
            
            .btn:hover { transform: translateY(-2px); }
            
            .btn:disabled {
                opacity: 0.5;
                cursor: not-allowed;
                transform: none;
            }
            
            .summary-card {
                background: #f8fafc;
                padding: 2rem;
                border-radius: 12px;
                margin-bottom: 2rem;
                border-left: 4px solid #667eea;
            }
            
            .summary-card h3 {
                color: #2d3748;
                margin-bottom: 1rem;
            }
            
            .summary-item {
                margin-bottom: 0.5rem;
            }
            
            .summary-item strong {
                color: #374151;
            }
            
            @media (max-width: 768px) {
                .container { padding: 0 1rem; }
                .icp-form { padding: 2rem 1.5rem; }
                .button-group { flex-direction: column; }
                .checkbox-group { grid-template-columns: 1fr; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎯 Build Your Ideal Customer Profile</h1>
                <p>Help us understand your target audience to create personalized content that converts</p>
            </div>
            
            <div class="icp-form">
                <div class="progress-bar">
                    <div class="progress-fill" id="progressFill"></div>
                </div>
                
                <!-- Step 1: Industry & Company -->
                <div class="step active" id="step1">
                    <h2>🏢 Tell us about your business</h2>
                    <p>Understanding your industry and company size helps us recommend the best content strategies.</p>
                    
                    <div class="form-group">
                        <label for="industry">What industry are you in?</label>
                        <select id="industry" name="industry" required>
                            <option value="">Select your industry</option>
                            <option value="Technology">Technology</option>
                            <option value="Healthcare">Healthcare</option>
                            <option value="Finance">Finance</option>
                            <option value="Education">Education</option>
                            <option value="E-commerce">E-commerce</option>
                            <option value="Manufacturing">Manufacturing</option>
                            <option value="Real Estate">Real Estate</option>
                            <option value="Marketing Agency">Marketing Agency</option>
                            <option value="Consulting">Consulting</option>
                            <option value="Media & Entertainment">Media & Entertainment</option>
                            <option value="Non-profit">Non-profit</option>
                            <option value="Government">Government</option>
                            <option value="Other">Other</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="company_size">What's your company size?</label>
                        <select id="company_size" name="company_size" required>
                            <option value="">Select company size</option>
                            <option value="Solo (1 person)">Solo (1 person)</option>
                            <option value="Small (2-10 people)">Small (2-10 people)</option>
                            <option value="Medium (11-50 people)">Medium (11-50 people)</option>
                            <option value="Large (51-200 people)">Large (51-200 people)</option>
                            <option value="Enterprise (200+ people)">Enterprise (200+ people)</option>
                        </select>
                    </div>
                    
                    <div class="button-group">
                        <div></div>
                        <button class="btn btn-primary" onclick="nextStep()" id="step1Next">Continue →</button>
                    </div>
                </div>
                
                <!-- Step 2: Content Goals -->
                <div class="step" id="step2">
                    <h2>🎯 What are your content goals?</h2>
                    <p>Select all that apply. This helps us understand what success looks like for you.</p>
                    
                    <div class="checkbox-group">
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Brand Awareness')">
                            <input type="checkbox" id="goal1" value="Brand Awareness">
                            <label for="goal1">Brand Awareness</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Lead Generation')">
                            <input type="checkbox" id="goal2" value="Lead Generation">
                            <label for="goal2">Lead Generation</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Customer Education')">
                            <input type="checkbox" id="goal3" value="Customer Education">
                            <label for="goal3">Customer Education</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Product Marketing')">
                            <input type="checkbox" id="goal4" value="Product Marketing">
                            <label for="goal4">Product Marketing</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Social Media Growth')">
                            <input type="checkbox" id="goal5" value="Social Media Growth">
                            <label for="goal5">Social Media Growth</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Internal Training')">
                            <input type="checkbox" id="goal6" value="Internal Training">
                            <label for="goal6">Internal Training</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Thought Leadership')">
                            <input type="checkbox" id="goal7" value="Thought Leadership">
                            <label for="goal7">Thought Leadership</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Customer Support')">
                            <input type="checkbox" id="goal8" value="Customer Support">
                            <label for="goal8">Customer Support</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Sales Enablement')">
                            <input type="checkbox" id="goal9" value="Sales Enablement">
                            <label for="goal9">Sales Enablement</label>
                        </div>
                    </div>
                    
                    <div class="button-group">
                        <button class="btn btn-secondary" onclick="prevStep()">← Back</button>
                        <button class="btn btn-primary" onclick="nextStep()" id="step2Next" disabled>Continue →</button>
                    </div>
                </div>
                
                <!-- Step 3: Content Types -->
                <div class="step" id="step3">
                    <h2>📝 What types of content do you create?</h2>
                    <p>Select the content formats you're most interested in creating.</p>
                    
                    <div class="checkbox-group">
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Social Media Posts')">
                            <input type="checkbox" id="type1" value="Social Media Posts">
                            <label for="type1">Social Media Posts</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Blog Articles')">
                            <input type="checkbox" id="type2" value="Blog Articles">
                            <label for="type2">Blog Articles</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Video Scripts')">
                            <input type="checkbox" id="type3" value="Video Scripts">
                            <label for="type3">Video Scripts</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Email Campaigns')">
                            <input type="checkbox" id="type4" value="Email Campaigns">
                            <label for="type4">Email Campaigns</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Product Descriptions')">
                            <input type="checkbox" id="type5" value="Product Descriptions">
                            <label for="type5">Product Descriptions</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Training Materials')">
                            <input type="checkbox" id="type6" value="Training Materials">
                            <label for="type6">Training Materials</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Marketing Copy')">
                            <input type="checkbox" id="type7" value="Marketing Copy">
                            <label for="type7">Marketing Copy</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Press Releases')">
                            <input type="checkbox" id="type8" value="Press Releases">
                            <label for="type8">Press Releases</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Case Studies')">
                            <input type="checkbox" id="type9" value="Case Studies">
                            <label for="type9">Case Studies</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'White Papers')">
                            <input type="checkbox" id="type10" value="White Papers">
                            <label for="type10">White Papers</label>
                        </div>
                    </div>
                    
                    <div class="button-group">
                        <button class="btn btn-secondary" onclick="prevStep()">← Back</button>
                        <button class="btn btn-primary" onclick="nextStep()" id="step3Next" disabled>Continue →</button>
                    </div>
                </div>
                
                <!-- Step 4: Target Audience -->
                <div class="step" id="step4">
                    <h2>👥 Who is your target audience?</h2>
                    <p>Understanding your audience helps us create content that resonates.</p>
                    
                    <div class="checkbox-group">
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'B2B Decision Makers')">
                            <input type="checkbox" id="audience1" value="B2B Decision Makers">
                            <label for="audience1">B2B Decision Makers</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Small Business Owners')">
                            <input type="checkbox" id="audience2" value="Small Business Owners">
                            <label for="audience2">Small Business Owners</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Consumers (B2C)')">
                            <input type="checkbox" id="audience3" value="Consumers (B2C)">
                            <label for="audience3">Consumers (B2C)</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Students/Educators')">
                            <input type="checkbox" id="audience4" value="Students/Educators">
                            <label for="audience4">Students/Educators</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Industry Professionals')">
                            <input type="checkbox" id="audience5" value="Industry Professionals">
                            <label for="audience5">Industry Professionals</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Technical Users')">
                            <input type="checkbox" id="audience6" value="Technical Users">
                            <label for="audience6">Technical Users</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Marketing Teams')">
                            <input type="checkbox" id="audience7" value="Marketing Teams">
                            <label for="audience7">Marketing Teams</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Sales Teams')">
                            <input type="checkbox" id="audience8" value="Sales Teams">
                            <label for="audience8">Sales Teams</label>
                        </div>
                        <div class="checkbox-item" onclick="toggleCheckbox(this, 'Customer Support')">
                            <input type="checkbox" id="audience9" value="Customer Support">
                            <label for="audience9">Customer Support</label>
                        </div>
                    </div>
                    
                    <div class="button-group">
                        <button class="btn btn-secondary" onclick="prevStep()">← Back</button>
                        <button class="btn btn-primary" onclick="nextStep()" id="step4Next" disabled>Continue →</button>
                    </div>
                </div>
                
                <!-- Step 5: Content Style & Volume -->
                <div class="step" id="step5">
                    <h2>🎨 Content preferences</h2>
                    <p>Tell us about your content style and volume needs.</p>
                    
                    <div class="form-group">
                        <label for="content_style">What's your preferred content style?</label>
                        <select id="content_style" name="content_style" required>
                            <option value="">Select content style</option>
                            <option value="Professional & Formal">Professional & Formal</option>
                            <option value="Casual & Conversational">Casual & Conversational</option>
                            <option value="Technical & Detailed">Technical & Detailed</option>
                            <option value="Creative & Engaging">Creative & Engaging</option>
                            <option value="Educational & Informative">Educational & Informative</option>
                            <option value="Persuasive & Sales-focused">Persuasive & Sales-focused</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="monthly_volume">How much content do you plan to create monthly?</label>
                        <select id="monthly_volume" name="monthly_volume" required>
                            <option value="">Select volume</option>
                            <option value="1-10 pieces">1-10 pieces</option>
                            <option value="11-50 pieces">11-50 pieces</option>
                            <option value="51-100 pieces">51-100 pieces</option>
                            <option value="101-500 pieces">101-500 pieces</option>
                            <option value="500+ pieces">500+ pieces</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="budget_range">What's your monthly budget range?</label>
                        <select id="budget_range" name="budget_range" required>
                            <option value="">Select budget range</option>
                            <option value="Under $100">Under $100</option>
                            <option value="$100 - $500">$100 - $500</option>
                            <option value="$500 - $1,000">$500 - $1,000</option>
                            <option value="$1,000 - $5,000">$1,000 - $5,000</option>
                            <option value="$5,000+">$5,000+</option>
                        </select>
                    </div>
                    
                    <div class="button-group">
                        <button class="btn btn-secondary" onclick="prevStep()">← Back</button>
                        <button class="btn btn-primary" onclick="nextStep()" id="step5Next">Continue →</button>
                    </div>
                </div>
                
                <!-- Step 6: Summary & Confirmation -->
                <div class="step" id="step6">
                    <h2>✅ Review Your Profile</h2>
                    <p>Please review your Ideal Customer Profile before we create your personalized dashboard.</p>
                    
                    <div class="summary-card" id="icpSummary">
                        <!-- Summary will be populated by JavaScript -->
                    </div>
                    
                    <div class="button-group">
                        <button class="btn btn-secondary" onclick="prevStep()">← Back</button>
                        <button class="btn btn-primary" onclick="completICP()">🚀 Create My Dashboard</button>
                    </div>
                </div>
            </div>
        </div>
        
        <script>
            let currentStep = 1;
            const totalSteps = 6;
            let icpData = {
                content_goals: [],
                content_types: [],
                target_audience: []
            };
            
            function updateProgress() {
                const progress = (currentStep / totalSteps) * 100;
                document.getElementById('progressFill').style.width = progress + '%';
            }
            
            function nextStep() {
                if (validateCurrentStep()) {
                    if (currentStep < totalSteps) {
                        document.getElementById(`step${currentStep}`).classList.remove('active');
                        currentStep++;
                        document.getElementById(`step${currentStep}`).classList.add('active');
                        updateProgress();
                        
                        if (currentStep === 6) {
                            generateSummary();
                        }
                    }
                }
            }
            
            function prevStep() {
                if (currentStep > 1) {
                    document.getElementById(`step${currentStep}`).classList.remove('active');
                    currentStep--;
                    document.getElementById(`step${currentStep}`).classList.add('active');
                    updateProgress();
                }
            }
            
            function validateCurrentStep() {
                switch (currentStep) {
                    case 1:
                        const industry = document.getElementById('industry').value;
                        const companySize = document.getElementById('company_size').value;
                        if (!industry || !companySize) {
                            alert('Please fill in all fields');
                            return false;
                        }
                        icpData.industry = industry;
                        icpData.company_size = companySize;
                        break;
                    case 2:
                        if (icpData.content_goals.length === 0) {
                            alert('Please select at least one content goal');
                            return false;
                        }
                        break;
                    case 3:
                        if (icpData.content_types.length === 0) {
                            alert('Please select at least one content type');
                            return false;
                        }
                        break;
                    case 4:
                        if (icpData.target_audience.length === 0) {
                            alert('Please select at least one target audience');
                            return false;
                        }
                        break;
                    case 5:
                        const style = document.getElementById('content_style').value;
                        const volume = document.getElementById('monthly_volume').value;
                        const budget = document.getElementById('budget_range').value;
                        if (!style || !volume || !budget) {
                            alert('Please fill in all fields');
                            return false;
                        }
                        icpData.content_style = style;
                        icpData.monthly_content_volume = volume;
                        icpData.budget_range = budget;
                        break;
                }
                return true;
            }
            
            function toggleCheckbox(element, value) {
                const checkbox = element.querySelector('input[type="checkbox"]');
                checkbox.checked = !checkbox.checked;
                
                if (checkbox.checked) {
                    element.classList.add('selected');
                } else {
                    element.classList.remove('selected');
                }
                
                // Update arrays based on step
                if (currentStep === 2) {
                    if (checkbox.checked) {
                        icpData.content_goals.push(value);
                    } else {
                        icpData.content_goals = icpData.content_goals.filter(g => g !== value);
                    }
                    document.getElementById('step2Next').disabled = icpData.content_goals.length === 0;
                } else if (currentStep === 3) {
                    if (checkbox.checked) {
                        icpData.content_types.push(value);
                    } else {
                        icpData.content_types = icpData.content_types.filter(t => t !== value);
                    }
                    document.getElementById('step3Next').disabled = icpData.content_types.length === 0;
                } else if (currentStep === 4) {
                    if (checkbox.checked) {
                        icpData.target_audience.push(value);
                    } else {
                        icpData.target_audience = icpData.target_audience.filter(a => a !== value);
                    }
                    document.getElementById('step4Next').disabled = icpData.target_audience.length === 0;
                }
            }
            
            function generateSummary() {
                const summary = document.getElementById('icpSummary');
                summary.innerHTML = `
                    <h3>Your Ideal Customer Profile</h3>
                    <div class="summary-item"><strong>Industry:</strong> ${icpData.industry}</div>
                    <div class="summary-item"><strong>Company Size:</strong> ${icpData.company_size}</div>
                    <div class="summary-item"><strong>Content Goals:</strong> ${icpData.content_goals.join(', ')}</div>
                    <div class="summary-item"><strong>Content Types:</strong> ${icpData.content_types.join(', ')}</div>
                    <div class="summary-item"><strong>Target Audience:</strong> ${icpData.target_audience.join(', ')}</div>
                    <div class="summary-item"><strong>Content Style:</strong> ${icpData.content_style}</div>
                    <div class="summary-item"><strong>Monthly Volume:</strong> ${icpData.monthly_content_volume}</div>
                    <div class="summary-item"><strong>Budget Range:</strong> ${icpData.budget_range}</div>
                `;
            }
            
            function completICP() {
                // Store ICP data
                localStorage.setItem('icp_profile', JSON.stringify(icpData));
                
                // Redirect to dashboard
                window.location.href = '/dashboard';
            }
            
            // Initialize
            updateProgress();
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/dashboard")
async def enterprise_dashboard():
    """Complete Enterprise Dashboard with ICP Integration"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dashboard - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: #f8fafc;
                min-height: 100vh;
            }
            
            .navbar {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 1rem 2rem;
                display: flex;
                justify-content: space-between;
                align-items: center;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            
            .navbar h1 { 
                font-size: 1.5rem; 
                background: linear-gradient(45deg, #fff, #f0f0f0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .navbar-nav { 
                display: flex; 
                gap: 1.5rem; 
                align-items: center;
            }
            
            .nav-link { 
                color: white; 
                text-decoration: none; 
                padding: 0.5rem 1rem; 
                border-radius: 5px; 
                transition: background 0.3s; 
                font-weight: 500;
            }
            
            .nav-link:hover { background: rgba(255,255,255,0.2); }
            
            .user-menu {
                display: flex;
                align-items: center;
                gap: 1rem;
            }
            
            .user-avatar {
                width: 40px;
                height: 40px;
                border-radius: 50%;
                background: rgba(255,255,255,0.2);
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: bold;
            }
            
            .main-content {
                max-width: 1400px;
                margin: 2rem auto;
                padding: 0 2rem;
            }
            
            .welcome-section {
                background: white;
                border-radius: 15px;
                padding: 2rem;
                margin-bottom: 2rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                border-left: 4px solid #667eea;
            }
            
            .welcome-section h2 {
                color: #2d3748;
                margin-bottom: 0.5rem;
                font-size: 1.8rem;
            }
            
            .welcome-section p {
                color: #718096;
                font-size: 1.1rem;
            }
            
            .dashboard-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 2rem;
                margin-bottom: 2rem;
            }
            
            .widget {
                background: white;
                border-radius: 15px;
                padding: 2rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                border: 1px solid #e5e7eb;
                transition: transform 0.3s ease;
            }
            
            .widget:hover { transform: translateY(-2px); }
            
            .widget h3 {
                color: #2d3748;
                margin-bottom: 1.5rem;
                font-size: 1.3rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }
            
            .widget-icon {
                font-size: 1.5rem;
            }
            
            .btn {
                display: inline-block;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 0.75rem 1.5rem;
                text-decoration: none;
                border-radius: 8px;
                border: none;
                cursor: pointer;
                font-weight: 600;
                margin: 0.5rem 0.5rem 0.5rem 0;
                transition: transform 0.2s;
                font-size: 0.9rem;
            }
            
            .btn:hover { transform: translateY(-2px); }
            .btn-success { background: linear-gradient(135deg, #10B981, #059669); }
            .btn-info { background: linear-gradient(135deg, #06B6D4, #0891B2); }
            .btn-warning { background: linear-gradient(135deg, #F59E0B, #D97706); }
            
            .stats-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 1rem;
                margin: 1rem 0;
            }
            
            .stat-item {
                background: #f8fafc;
                padding: 1.5rem 1rem;
                border-radius: 10px;
                text-align: center;
                border: 1px solid #e5e7eb;
            }
            
            .stat-number {
                font-size: 2rem;
                font-weight: bold;
                color: #667eea;
                margin-bottom: 0.5rem;
            }
            
            .stat-label {
                color: #718096;
                font-size: 0.9rem;
            }
            
            .recent-item {
                background: #f8fafc;
                padding: 1rem;
                border-radius: 8px;
                margin: 0.5rem 0;
                border-left: 4px solid #667eea;
            }
            
            .recent-item h4 {
                color: #2d3748;
                margin-bottom: 0.25rem;
                font-size: 1rem;
            }
            
            .recent-item p {
                color: #718096;
                font-size: 0.85rem;
            }
            
            .icp-summary {
                background: linear-gradient(135deg, #f0f4ff, #e0e7ff);
                border: 1px solid #c7d2fe;
                border-radius: 10px;
                padding: 1.5rem;
                margin-bottom: 1.5rem;
            }
            
            .icp-summary h4 {
                color: #3730a3;
                margin-bottom: 1rem;
                font-size: 1.1rem;
            }
            
            .icp-tags {
                display: flex;
                flex-wrap: wrap;
                gap: 0.5rem;
            }
            
            .icp-tag {
                background: #667eea;
                color: white;
                padding: 0.25rem 0.75rem;
                border-radius: 15px;
                font-size: 0.8rem;
                font-weight: 500;
            }
            
            .quick-actions {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1rem;
                margin-top: 1rem;
            }
            
            .action-card {
                background: #f8fafc;
                padding: 1.5rem;
                border-radius: 10px;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s ease;
                border: 2px solid transparent;
            }
            
            .action-card:hover {
                border-color: #667eea;
                transform: translateY(-2px);
            }
            
            .action-icon {
                font-size: 2rem;
                margin-bottom: 0.5rem;
            }
            
            .action-card h4 {
                color: #2d3748;
                margin-bottom: 0.5rem;
            }
            
            .action-card p {
                color: #718096;
                font-size: 0.9rem;
            }
            
            @media (max-width: 1200px) {
                .dashboard-grid { grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }
            }
            
            @media (max-width: 768px) {
                .navbar { flex-direction: column; gap: 1rem; padding: 1rem; }
                .navbar-nav { flex-wrap: wrap; justify-content: center; }
                .dashboard-grid { grid-template-columns: 1fr; }
                .main-content { padding: 0 1rem; }
            }
        </style>
    </head>
    <body>
        <nav class="navbar">
            <h1>Content X AI Studio</h1>
            <div class="navbar-nav">
                <a href="/dashboard" class="nav-link">Dashboard</a>
                <a href="#" class="nav-link">Projects</a>
                <a href="#" class="nav-link">Analytics</a>
                <a href="#" class="nav-link">Templates</a>
                <a href="#" class="nav-link">Team</a>
            </div>
            <div class="user-menu">
                <div class="user-avatar" id="userAvatar">U</div>
                <span id="userName">User</span>
            </div>
        </nav>
        
        <div class="main-content">
            <div class="welcome-section">
                <h2 id="welcomeMessage">Welcome to Your Content X Dashboard</h2>
                <p id="welcomeSubtext">Your personalized AI content generation workspace is ready!</p>
            </div>
            
            <div class="dashboard-grid">
                <!-- ICP Profile Summary -->
                <div class="widget">
                    <h3><span class="widget-icon">🎯</span>Your Content Profile</h3>
                    <div class="icp-summary" id="icpDisplay">
                        <h4>Ideal Customer Profile</h4>
                        <p>Complete your profile to get personalized recommendations</p>
                    </div>
                    <button class="btn btn-info" onclick="editICP()">Edit Profile</button>
                </div>
                
                <!-- Quick Actions -->
                <div class="widget">
                    <h3><span class="widget-icon">🚀</span>Quick Actions</h3>
                    <div class="quick-actions">
                        <div class="action-card" onclick="createContent('script')">
                            <div class="action-icon">📝</div>
                            <h4>New Script</h4>
                            <p>Generate AI scripts</p>
                        </div>
                        <div class="action-card" onclick="createContent('video')">
                            <div class="action-icon">🎥</div>
                            <h4>New Video</h4>
                            <p>Create video content</p>
                        </div>
                        <div class="action-card" onclick="viewAnalytics()">
                            <div class="action-icon">📊</div>
                            <h4>Analytics</h4>
                            <p>View performance</p>
                        </div>
                        <div class="action-card" onclick="browseTemplates()">
                            <div class="action-icon">📋</div>
                            <h4>Templates</h4>
                            <p>Browse library</p>
                        </div>
                    </div>
                </div>
                
                <!-- Account Status -->
                <div class="widget">
                    <h3><span class="widget-icon">👤</span>Account Status</h3>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-number" id="planCredits">500</div>
                            <div class="stat-label">Credits Left</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number" id="contentCreated">0</div>
                            <div class="stat-label">Content Created</div>
                        </div>
                    </div>
                    <div style="margin-top: 1rem;">
                        <p><strong>Plan:</strong> <span id="currentPlan">Professional</span></p>
                        <p><strong>Storage:</strong> 0.1GB used</p>
                    </div>
                    <button class="btn" onclick="upgradePlan()">⭐ Upgrade Plan</button>
                </div>
                
                <!-- Recent Activity -->
                <div class="widget">
                    <h3><span class="widget-icon">📈</span>Recent Activity</h3>
                    <div id="recentActivity">
                        <div class="recent-item">
                            <h4>Welcome to Content X!</h4>
                            <p>Account created • Just now</p>
                        </div>
                        <div class="recent-item">
                            <h4>ICP Profile Completed</h4>
                            <p>Profile setup finished • Just now</p>
                        </div>
                    </div>
                    <button class="btn btn-info" onclick="viewAllActivity()">View All Activity</button>
                </div>
                
                <!-- AI Content Generator -->
                <div class="widget">
                    <h3><span class="widget-icon">🤖</span>AI Content Generator</h3>
                    <p style="margin-bottom: 1rem; color: #718096;">Generate content based on your ICP:</p>
                    
                    <div style="margin: 1rem 0;">
                        <input type="text" id="contentTopic" placeholder="Enter your topic..." style="width: 100%; padding: 0.75rem; border: 1px solid #d1d5db; border-radius: 6px; margin-bottom: 0.5rem;">
                        
                        <select id="contentType" style="width: 100%; padding: 0.75rem; border: 1px solid #d1d5db; border-radius: 6px; margin-bottom: 0.5rem;">
                            <option value="script">Video Script</option>
                            <option value="blog">Blog Post</option>
                            <option value="social">Social Media Post</option>
                            <option value="email">Email Campaign</option>
                        </select>
                    </div>
                    
                    <button onclick="generateContent()" class="btn btn-success" id="generateBtn">✨ Generate Content</button>
                    
                    <div id="contentResult" style="margin-top: 1rem; display: none;"></div>
                </div>
                
                <!-- Performance Metrics -->
                <div class="widget">
                    <h3><span class="widget-icon">📊</span>Performance Metrics</h3>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-number">--</div>
                            <div class="stat-label">Avg Quality</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">$0</div>
                            <div class="stat-label">Cost Saved</div>
                        </div>
                    </div>
                    
                    <div style="margin-top: 1rem;">
                        <p><strong>Success Rate:</strong> --</p>
                        <p><strong>Avg Generation Time:</strong> --</p>
                    </div>
                    
                    <button class="btn btn-info" onclick="viewDetailedAnalytics()">📈 View Analytics</button>
                </div>
            </div>
        </div>
        
        <script>
            // Load user data and ICP profile
            function loadUserData() {
                const userEmail = localStorage.getItem('user_email') || 'user@example.com';
                const userName = localStorage.getItem('user_name') || 'Demo User';
                const selectedPlan = JSON.parse(localStorage.getItem('selected_plan') || '{}');
                const icpProfile = JSON.parse(localStorage.getItem('icp_profile') || '{}');
                
                // Update user info
                document.getElementById('userName').textContent = userName.split(' ')[0];
                document.getElementById('userAvatar').textContent = userName.charAt(0).toUpperCase();
                document.getElementById('welcomeMessage').textContent = `Welcome back, ${userName.split(' ')[0]}!`;
                
                // Update plan info
                if (selectedPlan.category && selectedPlan.tier) {
                    document.getElementById('currentPlan').textContent = `${selectedPlan.category} ${selectedPlan.tier}`;
                }
                
                // Display ICP profile
                if (Object.keys(icpProfile).length > 0) {
                    displayICPProfile(icpProfile);
                }
            }
            
            function displayICPProfile(icp) {
                const display = document.getElementById('icpDisplay');
                
                const tags = [
                    icp.industry,
                    icp.company_size,
                    icp.content_style,
                    ...icp.content_goals?.slice(0, 3) || []
                ].filter(Boolean);
                
                display.innerHTML = `
                    <h4>Your Content Profile</h4>
                    <p style="margin-bottom: 1rem; color: #4a5568;">${icp.industry} • ${icp.company_size}</p>
                    <div class="icp-tags">
                        ${tags.map(tag => `<span class="icp-tag">${tag}</span>`).join('')}
                    </div>
                `;
            }
            
            async function generateContent() {
                const btn = document.getElementById('generateBtn');
                const result = document.getElementById('contentResult');
                const topic = document.getElementById('contentTopic').value || 'Content Marketing Strategy';
                const type = document.getElementById('contentType').value;
                
                btn.textContent = '⏳ Generating...';
                btn.disabled = true;
                result.style.display = 'block';
                result.innerHTML = '<p style="color: #667eea;">🤖 AI is generating your content...</p>';
                
                try {
                    // Simulate API call
                    await new Promise(resolve => setTimeout(resolve, 2000));
                    
                    result.innerHTML = `
                        <div style="background: #d1fae5; padding: 1rem; border-radius: 8px; border: 1px solid #10b981;">
                            <h4 style="color: #059669; margin-bottom: 0.5rem;">✅ Content Generated!</h4>
                            <p><strong>Type:</strong> ${type}</p>
                            <p><strong>Topic:</strong> ${topic}</p>
                            <div style="margin-top: 0.5rem;">
                                <button onclick="viewContent()" class="btn btn-info" style="margin: 0; font-size: 0.8rem; padding: 0.5rem 1rem;">👁️ View</button>
                                <button onclick="editContent()" class="btn btn-warning" style="margin: 0 0 0 0.5rem; font-size: 0.8rem; padding: 0.5rem 1rem;">✏️ Edit</button>
                            </div>
                        </div>
                    `;
                    
                    // Update stats
                    const currentCount = parseInt(document.getElementById('contentCreated').textContent);
                    document.getElementById('contentCreated').textContent = currentCount + 1;
                    
                    const currentCredits = parseInt(document.getElementById('planCredits').textContent);
                    document.getElementById('planCredits').textContent = Math.max(0, currentCredits - 1);
                    
                } catch (error) {
                    result.innerHTML = `<div style="background: #fee2e2; padding: 1rem; border-radius: 8px; color: #dc2626;">❌ Error: ${error.message}</div>`;
                }
                
                btn.textContent = '✨ Generate Content';
                btn.disabled = false;
            }
            
            function createContent(type) {
                document.getElementById('contentType').value = type;
                document.getElementById('contentTopic').focus();
            }
            
            function editICP() {
                window.location.href = '/icp-builder';
            }
            
            function upgradePlan() {
                window.location.href = '/pricing';
            }
            
            function viewAnalytics() {
                alert('Analytics dashboard coming soon!');
            }
            
            function viewAllActivity() {
                alert('Activity history coming soon!');
            }
            
            function browseTemplates() {
                alert('Template library coming soon!');
            }
            
            function viewDetailedAnalytics() {
                alert('Detailed analytics coming soon!');
            }
            
            function viewContent() {
                alert('Content viewer coming soon!');
            }
            
            function editContent() {
                alert('Content editor coming soon!');
            }
            
            // Initialize dashboard
            loadUserData();
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    uptime = datetime.now(timezone.utc) - analytics_data["uptime_start"]
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "content-x-ai-studio",
        "version": "3.0.0",
        "uptime_seconds": int(uptime.total_seconds())
    }

# API Endpoints for functionality
@app.post("/api/scripts/generate")
async def generate_script_api(request: Request):
    """Generate AI script via API"""
    try:
        data = await request.json()
        topic = data.get("topic", "Content Creation")
        style = data.get("style", "professional")
        duration = data.get("duration", 60)
        
        # Generate script ID
        script_id = hashlib.md5(f"{topic}_{datetime.now(timezone.utc)}".encode()).hexdigest()[:12]
        
        # Simulate content generation
        content = f"Welcome to this {style} script about {topic}. In the next {duration} seconds, we'll explore key insights and actionable strategies that will help you achieve your content goals. This AI-generated script is tailored to your specific needs and audience preferences, ensuring maximum engagement and impact."
        
        word_count = len(content.split())
        cost = round(word_count * 0.002, 3)  # $0.002 per word
        quality_score = round(random.uniform(0.85, 0.98), 2)
        
        result = {
            "script_id": script_id,
            "topic": topic,
            "style": style,
            "duration": duration,
            "content": content,
            "word_count": word_count,
            "cost": cost,
            "quality_score": quality_score,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "completed"
        }
        
        # Update analytics
        analytics_data["total_scripts"] += 1
        analytics_data["total_requests"] += 1
        
        logger.info(f"Generated script {script_id} for topic: {topic}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating script: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
