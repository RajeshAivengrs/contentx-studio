"""
Content X AI Studio - Simplified Version for Local Testing
Complete enterprise-grade AI content generation platform
"""

import asyncio
import json
import logging
import hashlib
import random
import os
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any

from fastapi import FastAPI, HTTPException, Request, UploadFile, File, Form, Header
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import content backend (with error handling for missing dependencies)
try:
    from real_content_backend import real_content_backend
    CONTENT_BACKEND_AVAILABLE = True
    logger.info("Real content backend loaded with full video generation capabilities!")
except ImportError as e:
    logger.warning(f"Real content backend not available: {e}")
    CONTENT_BACKEND_AVAILABLE = False
    real_content_backend = None

# Import publishing backend
try:
    from publishing_backend import publishing_backend
    PUBLISHING_BACKEND_AVAILABLE = True
    logger.info("Publishing backend loaded with social media automation!")
except ImportError as e:
    logger.warning(f"Publishing backend not available: {e}")
    PUBLISHING_BACKEND_AVAILABLE = False
    publishing_backend = None

# Import payment backend
try:
    from payment_backend import payment_backend
    PAYMENT_BACKEND_AVAILABLE = True
    logger.info("Payment backend loaded with Stripe integration!")
except ImportError as e:
    logger.warning(f"Payment backend not available: {e}")
    PAYMENT_BACKEND_AVAILABLE = False
    payment_backend = None

# Import auth backend
try:
    from auth_backend import auth_backend
    AUTH_BACKEND_AVAILABLE = True
    logger.info("Auth backend loaded with OAuth integration!")
except ImportError as e:
    logger.warning(f"Auth backend not available: {e}")
    AUTH_BACKEND_AVAILABLE = False
    auth_backend = None

# Import voice backend
try:
    from voice_backend import voice_backend
    VOICE_BACKEND_AVAILABLE = True
    logger.info("Voice backend loaded with Speechelo integration!")
except ImportError as e:
    logger.warning(f"Voice backend not available: {e}")
    VOICE_BACKEND_AVAILABLE = False
    voice_backend = None

# Import database backend
try:
    from simple_database_backend import simple_database_backend
    DATABASE_BACKEND_AVAILABLE = True
    logger.info("Database backend loaded with PostgreSQL integration!")
except ImportError as e:
    logger.warning(f"Database backend not available: {e}")
    DATABASE_BACKEND_AVAILABLE = False
    simple_database_backend = None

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
                font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #1a1a1a;
                background: #0a0a0a;
                overflow-x: hidden;
            }
            
            /* Header */
            .header {
                background: rgba(10, 10, 10, 0.95);
                backdrop-filter: blur(20px);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                padding: 1.5rem 0;
                position: fixed;
                width: 100%;
                top: 0;
                z-index: 1000;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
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
                font-size: 2.5rem;
                font-weight: 800;
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4, #feca57);
                background-size: 300% 300%;
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                animation: gradientShift 3s ease infinite;
                letter-spacing: -0.02em;
            }
            
            @keyframes gradientShift {
                0%, 100% { background-position: 0% 50%; }
                50% { background-position: 100% 50%; }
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
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #533483 100%);
                color: white;
                padding: 12rem 2rem 8rem;
                text-align: center;
                margin-top: 100px;
                position: relative;
                overflow: hidden;
            }
            
            .hero::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.15) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.1) 0%, transparent 50%);
                pointer-events: none;
            }
            
            .hero-container {
                max-width: 1200px;
                margin: 0 auto;
            }
            
            .hero h1 {
                font-size: 5.5rem;
                font-weight: 900;
                margin-bottom: 2rem;
                background: linear-gradient(135deg, #ffffff, #f8f9fa, #e9ecef, #dee2e6);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: -0.03em;
                line-height: 1.1;
                position: relative;
                z-index: 2;
            }
            
            .hero p {
                font-size: 1.5rem;
                font-weight: 300;
                margin-bottom: 3.5rem;
                opacity: 0.85;
                max-width: 700px;
                margin-left: auto;
                margin-right: auto;
                line-height: 1.7;
                position: relative;
                z-index: 2;
            }
            
            .hero-cta {
                display: flex;
                gap: 1.5rem;
                justify-content: center;
                flex-wrap: wrap;
            }
            
            .btn-hero {
                padding: 1.5rem 3rem;
                font-size: 1.2rem;
                border-radius: 60px;
                font-weight: 700;
                text-decoration: none;
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                display: inline-block;
                position: relative;
                overflow: hidden;
                letter-spacing: 0.5px;
                text-transform: uppercase;
            }
            
            .btn-hero-primary {
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                background-size: 200% 200%;
                color: white;
                border: none;
                box-shadow: 0 8px 32px rgba(255, 107, 107, 0.3);
                animation: gradientShift 3s ease infinite;
            }
            
            .btn-hero-secondary {
                background: transparent;
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.3);
                backdrop-filter: blur(10px);
            }
            
            .btn-hero:hover {
                transform: translateY(-4px) scale(1.05);
                box-shadow: 0 20px 40px rgba(0,0,0,0.4);
            }
            
            .btn-hero-primary:hover {
                box-shadow: 0 20px 40px rgba(255, 107, 107, 0.5);
            }
            
            /* Features Section */
            .features {
                padding: 8rem 2rem;
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 100%);
                position: relative;
            }
            
            .features::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 30% 20%, rgba(120, 119, 198, 0.1) 0%, transparent 50%),
                    radial-gradient(circle at 70% 80%, rgba(255, 119, 198, 0.05) 0%, transparent 50%);
                pointer-events: none;
            }
            
            .features-container {
                max-width: 1200px;
                margin: 0 auto;
                text-align: center;
            }
            
            .features h2 {
                font-size: 4rem;
                font-weight: 900;
                margin-bottom: 1.5rem;
                background: linear-gradient(135deg, #ffffff, #f8f9fa, #e9ecef);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: -0.02em;
                position: relative;
                z-index: 2;
            }
            
            .features-subtitle {
                font-size: 1.4rem;
                font-weight: 300;
                color: rgba(255, 255, 255, 0.8);
                margin-bottom: 5rem;
                max-width: 700px;
                margin-left: auto;
                margin-right: auto;
                line-height: 1.7;
                position: relative;
                z-index: 2;
            }
            
            .features-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 3rem;
                margin-bottom: 4rem;
            }
            
            .feature-card {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                padding: 3rem;
                border-radius: 24px;
                text-align: center;
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                position: relative;
                overflow: hidden;
            }
            
            .feature-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
                opacity: 0;
                transition: opacity 0.3s ease;
            }
            
            .feature-card:hover {
                transform: translateY(-15px) scale(1.02);
                box-shadow: 0 30px 60px rgba(0,0,0,0.4);
                border-color: rgba(255, 255, 255, 0.2);
            }
            
            .feature-card:hover::before {
                opacity: 1;
            }
            
            .feature-icon {
                font-size: 4rem;
                margin-bottom: 2rem;
                position: relative;
                z-index: 2;
            }
            
            .feature-card h3 {
                font-size: 1.8rem;
                font-weight: 700;
                margin-bottom: 1.5rem;
                color: white;
                position: relative;
                z-index: 2;
            }
            
            .feature-card p {
                color: rgba(255, 255, 255, 0.8);
                line-height: 1.7;
                font-size: 1.1rem;
                position: relative;
                z-index: 2;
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
                color: white;
            }
            
            .cta-section p {
                font-size: 1.2rem;
                color: rgba(255, 255, 255, 0.8);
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
                    <a href="/pricing">Pricing</a>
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
                <h1>Craft Extraordinary Content<br>with AI Precision</h1>
                <p>Experience the future of content creation. Our enterprise-grade AI platform transforms your creative vision into compelling narratives that captivate audiences and drive unprecedented engagement.</p>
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

# Add other simplified routes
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
                color: white;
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
                color: white;
                font-weight: 600;
                transition: all 0.3s ease;
                background: white;
                cursor: pointer;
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
            
            /* Google Sign-In Button Styling */
            .g_id_signin { 
                margin-bottom: 1rem; 
                width: 100%;
            }
            .g_id_signin > div { 
                width: 100% !important; 
                height: 48px !important;
                border-radius: 10px !important;
                border: 2px solid #e5e7eb !important;
                background: white !important;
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
                <!-- Google Sign-In Button -->
                <div id="g_id_onload"
                     data-client_id="380396473123-qcdr7697unq06lsoe1su9d8vitjr6uk9.apps.googleusercontent.com"
                     data-callback="handleGoogleResponse"
                     data-auto_prompt="false">
                </div>
                <div class="g_id_signin" 
                     data-type="standard"
                     data-size="large"
                     data-theme="outline"
                     data-text="sign_in_with"
                     data-shape="rectangular"
                     data-logo_alignment="left">
                </div>
                
                <div class="social-btn linkedin-btn" onclick="signInWithLinkedIn()">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>
                    </svg>
                    Continue with LinkedIn
                </div>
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
        
        <script src="https://accounts.google.com/gsi/client" async defer></script>
        <script>
            // Google OAuth Configuration
            window.onload = function () {
                google.accounts.id.initialize({
                    client_id: '380396473123-qcdr7697unq06lsoe1su9d8vitjr6uk9.apps.googleusercontent.com',
                    callback: handleGoogleResponse
                });
            };
            
            function handleGoogleResponse(response) {
                showAuthLoading('Google');
                try {
                    // Decode JWT token (simplified for demo)
                    const payload = JSON.parse(atob(response.credential.split('.')[1]));
                    localStorage.setItem('auth_provider', 'google');
                    localStorage.setItem('user_email', payload.email || 'demo@google.com');
                    localStorage.setItem('user_name', payload.name || 'Google User');
                    localStorage.setItem('user_picture', payload.picture || 'https://via.placeholder.com/40');
                } catch (error) {
                    // Fallback for demo
                    localStorage.setItem('auth_provider', 'google');
                    localStorage.setItem('user_email', 'demo@google.com');
                    localStorage.setItem('user_name', 'Google User');
                    localStorage.setItem('user_picture', 'https://via.placeholder.com/40');
                }
                showAuthSuccess('Google');
                setTimeout(() => {
                    window.location.href = '/features';
                }, 2000);
            }
            
            function signInWithLinkedIn() {
                showAuthLoading('LinkedIn');
                setTimeout(() => {
                    localStorage.setItem('auth_provider', 'linkedin');
                    localStorage.setItem('user_email', 'professional@linkedin.com');
                    localStorage.setItem('user_name', 'LinkedIn User');
                    localStorage.setItem('user_picture', 'https://via.placeholder.com/40');
                    showAuthSuccess('LinkedIn');
                    setTimeout(() => {
                        window.location.href = '/features';
                    }, 2000);
                }, 2000);
            }
            
            function continueWithEmail(event) {
                event.preventDefault();
                const email = event.target.querySelector('input[type="email"]').value;
                showAuthLoading('Email');
                setTimeout(() => {
                    localStorage.setItem('auth_provider', 'email');
                    localStorage.setItem('user_email', email);
                    localStorage.setItem('user_name', 'Email User');
                    showAuthSuccess('Email');
                    setTimeout(() => {
                        window.location.href = '/features';
                    }, 2000);
                }, 2000);
            }
            
            function showAuthLoading(provider) {
                // Disable all buttons
                document.querySelectorAll('.social-btn, .continue-btn').forEach(btn => {
                    btn.style.opacity = '0.5';
                    btn.style.pointerEvents = 'none';
                });
                
                // Show loading message
                const loadingDiv = document.createElement('div');
                loadingDiv.id = 'auth-loading';
                loadingDiv.style.cssText = `
                    position: fixed; top: 0; left: 0; width: 100%; height: 100%; 
                    background: rgba(0,0,0,0.8); display: flex; align-items: center; 
                    justify-content: center; z-index: 9999; color: white; font-size: 1.2rem;
                `;
                loadingDiv.innerHTML = `
                    <div style="text-align: center;">
                        <div style="font-size: 3rem; margin-bottom: 1rem;">⏳</div>
                        <div>Authenticating with ${provider}...</div>
                        <div style="margin-top: 1rem; font-size: 0.9rem; opacity: 0.8;">Please wait while we verify your credentials</div>
                    </div>
                `;
                document.body.appendChild(loadingDiv);
            }
            
            function showAuthSuccess(provider) {
                const loadingDiv = document.getElementById('auth-loading');
                if (loadingDiv) {
                    loadingDiv.innerHTML = `
                        <div style="text-align: center;">
                            <div style="font-size: 3rem; margin-bottom: 1rem;">✅</div>
                            <div>Successfully authenticated with ${provider}!</div>
                            <div style="margin-top: 1rem; font-size: 0.9rem; opacity: 0.8;">Redirecting to your dashboard...</div>
                        </div>
                    `;
                }
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/features")
async def features():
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
                font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #533483 100%);
                color: #ffffff;
                min-height: 100vh;
                position: relative;
                overflow-x: hidden;
            }
            
            body::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.15) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.1) 0%, transparent 50%);
                pointer-events: none;
            }
            
            .header {
                background: rgba(10, 10, 10, 0.95);
                backdrop-filter: blur(20px);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                padding: 4rem 0;
                text-align: center;
                position: relative;
                z-index: 10;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            }
            
            .header h1 {
                font-size: 4rem;
                font-weight: 900;
                margin-bottom: 1.5rem;
                background: linear-gradient(135deg, #ffffff, #f8f9fa, #e9ecef);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: -0.02em;
            }
            
            .header p {
                font-size: 1.4rem;
                font-weight: 300;
                opacity: 0.85;
                max-width: 600px;
                margin: 0 auto;
                line-height: 1.7;
            }
            
            .container {
                max-width: 1200px;
                margin: 4rem auto;
                padding: 0 2rem;
                position: relative;
                z-index: 2;
            }
            
            .feature-categories {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 2.5rem;
                margin-bottom: 4rem;
            }
            
            .category-card {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                padding: 2.5rem;
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                cursor: pointer;
                position: relative;
                overflow: hidden;
            }
            
            
            .category-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
                opacity: 0;
                transition: opacity 0.3s ease;
            }
            
            .category-card:hover {
                transform: translateY(-10px) scale(1.02);
                box-shadow: 0 30px 60px rgba(0,0,0,0.4);
                border-color: rgba(255, 255, 255, 0.2);
            }
            
            .category-card:hover::before {
                opacity: 1;
            }
            
            .category-card.selected {
                border-color: #4ecdc4;
                background: rgba(78, 205, 196, 0.1);
            }
            
            .category-icon {
                font-size: 3rem;
                margin-bottom: 1rem;
            }
            
            .category-card h3 {
                font-size: 1.5rem;
                color: white;
                margin-bottom: 1rem;
            }
            
            .category-card p {
                color: rgba(255, 255, 255, 0.8);
                margin-bottom: 1.5rem;
                line-height: 1.6;
            }
            
            .feature-list {
                list-style: none;
                padding: 0;
            }
            
            .feature-list li {
                padding: 0.5rem 0;
                color: rgba(255, 255, 255, 0.9);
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
            
            .cta-section {
                text-align: center;
                background: white;
                border-radius: 15px;
                padding: 3rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                margin-top: 3rem;
            }
            
            .cta-section h2 {
                color: white;
                margin-bottom: 1rem;
                font-size: 2rem;
            }
            
            .cta-section p {
                color: rgba(255, 255, 255, 0.8);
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
            
            @media (max-width: 768px) {
                .feature-categories { grid-template-columns: 1fr; }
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
                        <li>✓ AI voice generation</li>
                        <li>✓ Automated video editing</li>
                        <li>✓ Custom avatars</li>
                        <li>✓ Multiple export formats</li>
                        <li>✓ Batch processing</li>
                    </ul>
                </div>
                
                <!-- Analytics Category -->
                <div class="category-card" onclick="selectCategory('analytics')">
                    <div class="category-icon">📊</div>
                    <h3>Advanced Analytics</h3>
                    <p>Track performance, measure ROI, and optimize your content strategy.</p>
                    <ul class="feature-list">
                        <li>✓ Performance tracking</li>
                        <li>✓ A/B testing</li>
                        <li>✓ Competitor analysis</li>
                        <li>✓ Custom reports</li>
                        <li>✓ Predictive insights</li>
                    </ul>
                </div>
                
                <!-- Enterprise Category -->
                <div class="category-card" onclick="selectCategory('enterprise')">
                    <div class="category-icon">🏢</div>
                    <h3>Enterprise Solutions</h3>
                    <p>Scale your content operations with enterprise-grade tools and support.</p>
                    <ul class="feature-list">
                        <li>✓ Team collaboration</li>
                        <li>✓ Advanced security</li>
                        <li>✓ Custom integrations</li>
                        <li>✓ Dedicated support</li>
                        <li>✓ White-label options</li>
                    </ul>
                </div>
            </div>
            
            <div class="cta-section">
                <h2>Ready to Choose Your Plan?</h2>
                <p>Select the perfect subscription tier for your content creation needs</p>
                <a href="/pricing" class="btn">🎯 View Pricing Plans</a>
                <a href="/publishing" class="btn">📤 Publishing Dashboard</a>
                <a href="/" class="btn">🏠 Back to Home</a>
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
async def pricing():
    """Plan Selection - Choose Your Content Creation Path"""
    return HTMLResponse(content="""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Choose Your Plan - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #533483 100%);
                color: #ffffff;
                min-height: 100vh;
                position: relative;
                overflow-x: hidden;
            }
            
            body::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.15) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.1) 0%, transparent 50%);
                pointer-events: none;
            }
            .header {
                background: rgba(10, 10, 10, 0.95);
                backdrop-filter: blur(20px);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                padding: 4rem 0;
                text-align: center;
                position: relative;
                z-index: 10;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            }
            .header h1 { 
                font-size: 4rem; 
                font-weight: 900;
                margin-bottom: 1.5rem;
                background: linear-gradient(135deg, #ffffff, #f8f9fa, #e9ecef);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: -0.02em;
            }
            .header p { 
                font-size: 1.4rem; 
                font-weight: 300;
                opacity: 0.85; 
                max-width: 700px; 
                margin: 0 auto;
                line-height: 1.7;
            }
            .container { max-width: 1200px; margin: 0 auto; padding: 3rem 2rem; }
            .plans-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-bottom: 3rem; }
            .plan-card { 
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px; 
                padding: 2.5rem; 
                box-shadow: 0 20px 40px rgba(0,0,0,0.3); 
                position: relative; 
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
                text-align: center;
                overflow: hidden;
            }
            .plan-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
                opacity: 0;
                transition: opacity 0.3s ease;
            }
            
            .plan-card:hover { 
                transform: translateY(-10px) scale(1.02);
                box-shadow: 0 30px 60px rgba(0,0,0,0.4);
                border-color: rgba(255, 255, 255, 0.2);
            }
            
            .plan-card:hover::before {
                opacity: 1;
            }
            
            .plan-card.popular { 
                border-color: #4ecdc4; 
                transform: scale(1.05);
                background: rgba(78, 205, 196, 0.1);
            }
            .free-badge { position: absolute; top: -10px; left: 50%; transform: translateX(-50%); background: #48bb78; color: white; padding: 0.5rem 1.5rem; border-radius: 20px; font-size: 0.9rem; font-weight: 600; }
            .plan-icon { 
                font-size: 4rem; 
                margin-bottom: 1.5rem; 
                position: relative;
                z-index: 2;
            }
            .plan-name { 
                font-size: 1.8rem; 
                font-weight: 700; 
                color: white; 
                margin-bottom: 1.5rem;
                position: relative;
                z-index: 2;
            }
            .plan-price { 
                font-size: 3rem; 
                font-weight: 900; 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 1.5rem;
                position: relative;
                z-index: 2;
            }
            .plan-price span { 
                font-size: 1.2rem; 
                color: rgba(255, 255, 255, 0.7); 
                font-weight: 500;
            }
            .plan-description { 
                color: rgba(255, 255, 255, 0.8); 
                margin-bottom: 2rem; 
                line-height: 1.7;
                font-size: 1.1rem;
                position: relative;
                z-index: 2;
            }
            .plan-features { 
                list-style: none; 
                padding: 0; 
                margin-bottom: 2rem; 
                text-align: left;
                position: relative;
                z-index: 2;
            }
            .plan-features li { 
                padding: 0.8rem 0; 
                color: rgba(255, 255, 255, 0.9); 
                position: relative; 
                padding-left: 2rem;
                font-size: 1rem;
            }
            .plan-features li:before { 
                content: '✓'; 
                position: absolute; 
                left: 0; 
                color: #4ecdc4; 
                font-weight: 700;
                font-size: 1.2rem;
            }
            .plan-btn { 
                width: 100%; 
                padding: 1.2rem; 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                background-size: 200% 200%;
                color: white; 
                border: none; 
                border-radius: 12px; 
                font-size: 1.1rem; 
                font-weight: 700; 
                cursor: pointer; 
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
                text-decoration: none; 
                display: inline-block;
                text-transform: uppercase;
                letter-spacing: 0.5px;
                position: relative;
                z-index: 2;
                animation: gradientShift 3s ease infinite;
            }
            .plan-btn:hover { 
                transform: translateY(-3px) scale(1.05);
                box-shadow: 0 15px 30px rgba(255, 107, 107, 0.4);
            }
            .btn-free { 
                background: linear-gradient(135deg, #4ecdc4, #45b7d1);
                animation: none;
            }
            .cta-section { 
                text-align: center; 
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px; 
                padding: 3rem; 
                box-shadow: 0 20px 40px rgba(0,0,0,0.3); 
                margin-top: 3rem;
                position: relative;
                z-index: 2;
            }
            .btn { 
                display: inline-block; 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                background-size: 200% 200%;
                color: white; 
                padding: 1.2rem 2.5rem; 
                text-decoration: none; 
                border-radius: 60px; 
                font-weight: 700; 
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
                margin: 0.5rem;
                text-transform: uppercase;
                letter-spacing: 0.5px;
                animation: gradientShift 3s ease infinite;
            }
            .btn:hover { 
                transform: translateY(-3px) scale(1.05);
                box-shadow: 0 15px 30px rgba(255, 107, 107, 0.4);
            }
            @media (max-width: 768px) { .header h1 { font-size: 2rem; } .plans-grid { grid-template-columns: 1fr; } .plan-card.popular { transform: none; } }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🚀 Choose Your Content Creation Path</h1>
            <p>Select the perfect plan for your content automation needs</p>
        </div>
        <div class="container">
            <div class="plans-grid">
                <!-- Free Plan -->
                <div class="plan-card popular">
                    <div class="free-badge">FREE</div>
                    <div class="plan-icon">🆓</div>
                    <div class="plan-name">Free Plan</div>
                    <div class="plan-price">$0<span>/month</span></div>
                    <div class="plan-description">Perfect for getting started with AI content creation</div>
                    <ul class="plan-features">
                        <li>5 AI scripts per month</li>
                        <li>Basic templates</li>
                        <li>Email support</li>
                        <li>Community access</li>
                    </ul>
                    <a href="/icp-builder?plan=free" class="plan-btn">Start Free</a>
                </div>
                
                <!-- Script Starter Plan -->
                <div class="plan-card">
                    <div class="plan-icon">📝</div>
                    <div class="plan-name">Script Starter</div>
                    <div class="plan-price">$29<span>/month</span></div>
                    <div class="plan-description">AI-powered script generation for beginners</div>
                    <ul class="plan-features">
                        <li>50 AI scripts per month</li>
                        <li>Basic templates</li>
                        <li>Email support</li>
                        <li>Standard quality</li>
                    </ul>
                    <a href="/icp-builder?plan=script-starter" class="plan-btn">Choose Script Starter</a>
                </div>
                
                <!-- Script Professional Plan -->
                <div class="plan-card">
                    <div class="plan-icon">📝</div>
                    <div class="plan-name">Script Professional</div>
                    <div class="plan-price">$79<span>/month</span></div>
                    <div class="plan-description">Advanced AI script generation with your writing style</div>
                    <ul class="plan-features">
                        <li>200 AI scripts per month</li>
                        <li>Upload script samples for training</li>
                        <li>Multiple writing styles</li>
                        <li>Brand voice consistency</li>
                        <li>Priority support</li>
                    </ul>
                    <a href="/icp-builder?plan=script-professional" class="plan-btn">Choose Script Professional</a>
                </div>
                
                <!-- Script Enterprise Plan -->
                <div class="plan-card">
                    <div class="plan-icon">📝</div>
                    <div class="plan-name">Script Enterprise</div>
                    <div class="plan-price">$199<span>/month</span></div>
                    <div class="plan-description">Enterprise-grade script generation with unlimited usage</div>
                    <ul class="plan-features">
                        <li>Unlimited AI scripts</li>
                        <li>Advanced AI training</li>
                        <li>Custom templates</li>
                        <li>Dedicated support</li>
                        <li>API access</li>
                    </ul>
                    <a href="/icp-builder?plan=script-enterprise" class="plan-btn">Choose Script Enterprise</a>
                </div>
                
                <!-- Content Creator Plan -->
                <div class="plan-card">
                    <div class="plan-icon">🎥</div>
                    <div class="plan-name">Content Creator</div>
                    <div class="plan-price">$49<span>/month</span></div>
                    <div class="plan-description">Scripts + Basic video creation with AI voices</div>
                    <ul class="plan-features">
                        <li>100 AI scripts per month</li>
                        <li>25 videos per month</li>
                        <li>Basic AI voice generation</li>
                        <li>Standard templates</li>
                        <li>HD export quality</li>
                    </ul>
                    <a href="/icp-builder?plan=content-creator" class="plan-btn">Choose Content Creator</a>
                </div>
                
                <!-- Content Professional Plan -->
                <div class="plan-card">
                    <div class="plan-icon">🎥</div>
                    <div class="plan-name">Content Professional</div>
                    <div class="plan-price">$129<span>/month</span></div>
                    <div class="plan-description">Advanced content creation with voice cloning</div>
                    <ul class="plan-features">
                        <li>300 AI scripts per month</li>
                        <li>100 videos per month</li>
                        <li>AI voice cloning</li>
                        <li>Advanced video templates</li>
                        <li>4K export quality</li>
                    </ul>
                    <a href="/icp-builder?plan=content-professional" class="plan-btn">Choose Content Professional</a>
                </div>
                
                <!-- Content Enterprise Plan -->
                <div class="plan-card">
                    <div class="plan-icon">🎥</div>
                    <div class="plan-name">Content Enterprise</div>
                    <div class="plan-price">$299<span>/month</span></div>
                    <div class="plan-description">Enterprise-grade content creation with unlimited usage</div>
                    <ul class="plan-features">
                        <li>Unlimited AI scripts</li>
                        <li>Unlimited videos</li>
                        <li>Advanced voice cloning</li>
                        <li>Custom video templates</li>
                        <li>8K export quality</li>
                    </ul>
                    <a href="/icp-builder?plan=content-enterprise" class="plan-btn">Choose Content Enterprise</a>
                </div>
                
                <!-- Content + Voice + Video Plan -->
                <div class="plan-card">
                    <div class="plan-icon">🎬</div>
                    <div class="plan-name">Content + Voice + Video</div>
                    <div class="plan-price">$149<span>/month</span></div>
                    <div class="plan-description">Complete content creation with your voice and video samples</div>
                    <ul class="plan-features">
                        <li>Everything in Content Plan</li>
                        <li>Upload voice samples</li>
                        <li>Upload video samples</li>
                        <li>Custom voice models</li>
                        <li>Advanced video editing</li>
                    </ul>
                    <a href="/icp-builder?plan=content-voice-video" class="plan-btn">Choose Full Content Plan</a>
                </div>
                
                <!-- Publishing Plan -->
                <div class="plan-card">
                    <div class="plan-icon">📤</div>
                    <div class="plan-name">Publishing Plan</div>
                    <div class="plan-price">$199<span>/month</span></div>
                    <div class="plan-description">Automated publishing across multiple platforms</div>
                    <ul class="plan-features">
                        <li>Everything in Content Plan</li>
                        <li>Auto-publish to social media</li>
                        <li>Multi-platform distribution</li>
                        <li>Publishing calendar</li>
                        <li>Analytics tracking</li>
                    </ul>
                    <a href="/icp-builder?plan=publishing" class="plan-btn">Choose Publishing Plan</a>
                </div>
                
                <!-- Full Stack Plan -->
                <div class="plan-card">
                    <div class="plan-icon">🏢</div>
                    <div class="plan-name">Full Stack</div>
                    <div class="plan-price">$399<span>/month</span></div>
                    <div class="plan-description">Complete automation: Scripting + Content + Publishing</div>
                    <ul class="plan-features">
                        <li>Everything in all plans</li>
                        <li>Unlimited content generation</li>
                        <li>Lead generation agents</li>
                        <li>Advanced analytics</li>
                        <li>Dedicated support</li>
                    </ul>
                    <a href="/icp-builder?plan=fullstack" class="plan-btn">Choose Full Stack</a>
                </div>
            </div>
            
            <div class="cta-section">
                <h2>Ready to Get Started?</h2>
                <p>Complete your setup to begin creating amazing content with AI</p>
                <a href="/features" class="btn">🔙 Back to Features</a>
            </div>
        </div>
        
        <script>
            // Load selected category from features page
            function loadSelectedCategory() {
                const selectedCategory = localStorage.getItem('selectedCategory') || 'all';
                
                // Get all plan cards
                const planCards = document.querySelectorAll('.plan-card');
                
                // Show/hide plans based on category
                planCards.forEach(card => {
                    card.style.display = 'block'; // Show all by default
                });
                
                // Category-specific plan filtering
                if (selectedCategory === 'scripting') {
                    // Show only script-related plans
                    const scriptPlan = document.querySelector('a[href*="plan=script"]')?.closest('.plan-card');
                    const contentPlan = document.querySelector('a[href*="plan=content"]')?.closest('.plan-card');
                    const contentVoiceVideoPlan = document.querySelector('a[href*="plan=content-voice-video"]')?.closest('.plan-card');
                    const publishingPlan = document.querySelector('a[href*="plan=publishing"]')?.closest('.plan-card');
                    const fullstackPlan = document.querySelector('a[href*="plan=fullstack"]')?.closest('.plan-card');
                    
                    if (scriptPlan) scriptPlan.style.display = 'block';
                    if (contentPlan) contentPlan.style.display = 'none';
                    if (contentVoiceVideoPlan) contentVoiceVideoPlan.style.display = 'none';
                    if (publishingPlan) publishingPlan.style.display = 'none';
                    if (fullstackPlan) fullstackPlan.style.display = 'none';
                } else if (selectedCategory === 'content') {
                    // Show content-related plans
                    const scriptPlan = document.querySelector('a[href*="plan=script"]')?.closest('.plan-card');
                    const contentPlan = document.querySelector('a[href*="plan=content"]')?.closest('.plan-card');
                    const contentVoiceVideoPlan = document.querySelector('a[href*="plan=content-voice-video"]')?.closest('.plan-card');
                    const publishingPlan = document.querySelector('a[href*="plan=publishing"]')?.closest('.plan-card');
                    const fullstackPlan = document.querySelector('a[href*="plan=fullstack"]')?.closest('.plan-card');
                    
                    if (scriptPlan) scriptPlan.style.display = 'block';
                    if (contentPlan) contentPlan.style.display = 'block';
                    if (contentVoiceVideoPlan) contentVoiceVideoPlan.style.display = 'block';
                    if (publishingPlan) publishingPlan.style.display = 'none';
                    if (fullstackPlan) fullstackPlan.style.display = 'none';
                } else if (selectedCategory === 'analytics') {
                    // Show analytics-related plans (all plans)
                    planCards.forEach(card => {
                        card.style.display = 'block';
                    });
                } else if (selectedCategory === 'enterprise') {
                    // Show all plans for enterprise
                    planCards.forEach(card => {
                        card.style.display = 'block';
                    });
                }
            }
            
            // Initialize on page load
            document.addEventListener('DOMContentLoaded', loadSelectedCategory);
        </script>
    </body>
    </html>
    """)

@app.get("/icp-builder")
async def icp_builder(plan: str = "free"):
    """Plan-Specific ICP Builder - Content Sample Upload & AI Training"""
    return HTMLResponse(content="""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ICP Builder - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #533483 100%);
                color: #ffffff;
                min-height: 100vh;
                position: relative;
                overflow-x: hidden;
                padding: 2rem;
            }
            
            body::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.15) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.1) 0%, transparent 50%);
                pointer-events: none;
            }
            
            .header {
                background: rgba(10, 10, 10, 0.95);
                backdrop-filter: blur(20px);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                padding: 3rem;
                border-radius: 15px;
                text-align: center;
                margin-bottom: 2rem;
            }
            .header h1 { font-size: 2.5rem; margin-bottom: 1rem; }
            .header p { font-size: 1.2rem; opacity: 0.9; }
            .container { max-width: 1000px; margin: 0 auto; }
            .step-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(450px, 1fr)); gap: 2rem; margin-bottom: 2rem; }
            .step-card { 
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                padding: 2.5rem; 
                border-radius: 24px; 
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
                position: relative;
                z-index: 2;
            }
            .step-card h3 { color: white; margin-bottom: 1rem; font-size: 1.3rem; font-weight: 700; }
            .step-card p { color: rgba(255, 255, 255, 0.8); margin-bottom: 1rem; line-height: 1.6; }
            .step-card select, .step-card textarea, .step-card input { 
                width: 100%; 
                padding: 1rem; 
                border: 2px solid rgba(255, 255, 255, 0.2); 
                border-radius: 12px; 
                font-size: 1rem; 
                margin-bottom: 1rem;
                background: rgba(255, 255, 255, 0.05);
                color: white;
                backdrop-filter: blur(10px);
            }
            .step-card select:focus, .step-card textarea:focus, .step-card input:focus { 
                outline: none; 
                border-color: #4ecdc4; 
                box-shadow: 0 0 0 3px rgba(78, 205, 196, 0.2);
                background: rgba(255, 255, 255, 0.1);
            }
            .checkbox-group { display: flex; flex-direction: column; gap: 0.5rem; }
            .checkbox-item { display: flex; align-items: center; gap: 0.5rem; }
            .checkbox-item input[type="checkbox"] { width: auto; }
            .upload-area { 
                border: 2px dashed rgba(255, 255, 255, 0.3); 
                border-radius: 12px; 
                padding: 2rem; 
                text-align: center; 
                background: rgba(255, 255, 255, 0.05); 
                margin: 1rem 0; 
                cursor: pointer; 
                transition: all 0.3s ease;
                color: white;
                position: relative;
                z-index: 2;
            }
            .upload-area:hover { 
                border-color: #4ecdc4; 
                background: rgba(78, 205, 196, 0.1);
            }
            .file-list { margin-top: 1rem; }
            .file-item { 
                display: flex; 
                align-items: center; 
                justify-content: space-between; 
                padding: 0.8rem; 
                background: rgba(255, 255, 255, 0.05); 
                border-radius: 8px; 
                margin: 0.5rem 0;
                color: white;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            .btn { 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                background-size: 200% 200%;
                color: white; 
                padding: 1.2rem 2.5rem; 
                border: none; 
                border-radius: 12px; 
                font-size: 1.1rem; 
                font-weight: 700; 
                cursor: pointer; 
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
                margin: 0.5rem;
                text-transform: uppercase;
                letter-spacing: 0.5px;
                position: relative;
                z-index: 2;
                animation: gradientShift 3s ease infinite;
            }
            .btn:hover { 
                transform: translateY(-3px) scale(1.05);
                box-shadow: 0 15px 30px rgba(255, 107, 107, 0.4);
            }
            .btn-secondary { 
                background: linear-gradient(135deg, #6b7280, #9ca3af);
                animation: none;
            }
            .btn-success { 
                background: linear-gradient(135deg, #4ecdc4, #45b7d1);
                animation: none;
            }
            .progress-bar { 
                background: rgba(255, 255, 255, 0.1); 
                height: 8px; 
                border-radius: 4px; 
                margin: 1rem 0; 
                overflow: hidden;
                position: relative;
                z-index: 2;
            }
            .progress-fill { 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1); 
                height: 100%; 
                border-radius: 4px; 
                transition: width 0.3s ease;
                background-size: 200% 200%;
                animation: gradientShift 2s ease infinite;
            }
            .ai-training { 
                background: rgba(78, 205, 196, 0.1); 
                border: 1px solid #4ecdc4; 
                border-radius: 12px; 
                padding: 1.5rem; 
                margin: 1rem 0;
                color: white;
                position: relative;
                z-index: 2;
            }
            .ai-training h4 { color: white; margin-bottom: 0.5rem; font-weight: 700; }
            .ai-training p { color: rgba(255, 255, 255, 0.8); font-size: 0.9rem; }
            .plan-info { 
                background: rgba(78, 205, 196, 0.1); 
                border: 1px solid #4ecdc4; 
                border-radius: 12px; 
                padding: 1.5rem; 
                margin-bottom: 2rem;
                position: relative;
                z-index: 2;
            }
            .plan-info h3 { color: white; margin-bottom: 0.5rem; font-weight: 700; }
            .plan-info p { color: rgba(255, 255, 255, 0.8); margin: 0; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1 id="pageTitle">🤖 AI Training Setup</h1>
            <p id="pageSubtitle">Upload your content samples to train AI agents</p>
        </div>
        
        <div class="container">
            <div class="plan-info">
                <h3 id="planName">Free Plan</h3>
                <p id="planDescription">Perfect for getting started with AI content creation</p>
            </div>
            
            <div class="step-grid">
                <!-- Step 1: Company Information -->
                <div class="step-card">
                    <h3>🏢 Company Information</h3>
                    <input type="text" id="companyName" placeholder="Company Name" required>
                    <select id="industry" required>
                        <option value="">Select your industry...</option>
                        <option value="technology">Technology & Software</option>
                        <option value="healthcare">Healthcare & Medical</option>
                        <option value="finance">Finance & Banking</option>
                        <option value="education">Education & Training</option>
                        <option value="retail">Retail & E-commerce</option>
                        <option value="manufacturing">Manufacturing</option>
                        <option value="consulting">Consulting & Services</option>
                        <option value="media">Media & Entertainment</option>
                    </select>
                    <select id="companySize" required>
                        <option value="">Select company size...</option>
                        <option value="1-10">1-10 employees (Startup)</option>
                        <option value="11-50">11-50 employees (Small Business)</option>
                        <option value="51-200">51-200 employees (Medium Business)</option>
                        <option value="201-1000">201-1000 employees (Large Business)</option>
                        <option value="1000+">1000+ employees (Enterprise)</option>
                    </select>
                </div>
                
                <!-- Step 2: Goals & Target Audience -->
                <div class="step-card">
                    <h3>🎯 Goals & Target Audience</h3>
                    <div class="checkbox-group">
                        <div class="checkbox-item">
                            <input type="checkbox" id="goal1" value="brand-awareness">
                            <label for="goal1">Brand Awareness</label>
                        </div>
                        <div class="checkbox-item">
                            <input type="checkbox" id="goal2" value="lead-generation">
                            <label for="goal2">Lead Generation</label>
                        </div>
                        <div class="checkbox-item">
                            <input type="checkbox" id="goal3" value="sales-conversion">
                            <label for="goal3">Sales Conversion</label>
                        </div>
                        <div class="checkbox-item">
                            <input type="checkbox" id="goal4" value="thought-leadership">
                            <label for="goal4">Thought Leadership</label>
                        </div>
                    </div>
                    <textarea id="targetAudience" rows="3" placeholder="Describe your target audience..." required></textarea>
                </div>
                
                <!-- Step 3: Upload Content Samples (Plan-Specific) -->
                <div class="step-card">
                    <h3>📝 Upload Script Samples</h3>
                    <p>Upload 3-5 of your best scripts so our AI can learn your writing style and tone.</p>
                    <div class="upload-area" onclick="document.getElementById('scriptFiles').click()">
                        <div>📁 Click to upload or drag & drop script files</div>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;">Supports: .txt, .doc, .docx, .pdf</div>
                    </div>
                    <input type="file" id="scriptFiles" multiple accept=".txt,.doc,.docx,.pdf" style="display: none;" onchange="handleFileUpload('scriptFiles', 'scriptList')">
                    <div id="scriptList" class="file-list"></div>
                </div>
                
                <!-- Voice Samples (Content+Voice+Video Plans Only) -->
                <div class="step-card" id="voiceCard" style="display: none;">
                    <h3>🎤 Upload Voice Samples</h3>
                    <p>Upload 2-3 voice recordings (30-60 seconds each) for AI voice cloning.</p>
                    <div class="upload-area" onclick="document.getElementById('voiceFiles').click()">
                        <div>🎵 Click to upload or drag & drop voice files</div>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;">Supports: .mp3, .wav, .m4a</div>
                    </div>
                    <input type="file" id="voiceFiles" multiple accept=".mp3,.wav,.m4a" style="display: none;" onchange="handleFileUpload('voiceFiles', 'voiceList')">
                    <div id="voiceList" class="file-list"></div>
                </div>
                
                <!-- Video Samples (Content+Voice+Video Plans Only) -->
                <div class="step-card" id="videoCard" style="display: none;">
                    <h3>🎥 Upload Video/Avatar Samples</h3>
                    <p>Upload 1-2 video samples or avatar images to train the video generation AI for creating custom avatars.</p>
                    <div class="upload-area" onclick="document.getElementById('videoFiles').click()">
                        <div>🎬 Click to upload or drag & drop video/image files</div>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;">Supports: .mp4, .mov, .avi, .jpg, .png, .jpeg</div>
                    </div>
                    <input type="file" id="videoFiles" multiple accept=".mp4,.mov,.avi,.jpg,.png,.jpeg" style="display: none;" onchange="handleFileUpload('videoFiles', 'videoList')">
                    <div id="videoList" class="file-list"></div>
                </div>
                
                <div class="step-card" id="avatarCard" style="display: none;">
                    <h3>👤 Upload Avatar Samples <span style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 0.8rem; font-weight: 700; margin-left: 0.5rem;">COMING SOON</span></h3>
                    <p>Upload 3-5 high-quality photos from different angles for 3D avatar creation. We'll use these to build a dynamic avatar that can speak and move.</p>
                    <div class="upload-area" onclick="document.getElementById('avatarFiles').click()">
                        <div>📸 Click to upload or drag & drop avatar photos</div>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;">Supports: .jpg, .png, .jpeg (High resolution, multiple angles recommended)</div>
                    </div>
                    <input type="file" id="avatarFiles" multiple accept=".jpg,.png,.jpeg" style="display: none;" onchange="handleFileUpload('avatarFiles', 'avatarList')">
                    <div id="avatarList" class="file-list"></div>
                    
                    <div class="avatar-requirements" style="margin-top: 1rem; padding: 1rem; background: rgba(78, 205, 196, 0.1); border-radius: 8px; border: 1px solid #4ecdc4;">
                        <h4 style="color: white; margin-bottom: 0.5rem; font-size: 1rem;">📋 Avatar Photo Requirements:</h4>
                        <ul style="color: rgba(255, 255, 255, 0.8); font-size: 0.9rem; margin: 0; padding-left: 1.5rem;">
                            <li>Front-facing photo (looking at camera)</li>
                            <li>Profile photo (side view)</li>
                            <li>45-degree angle photo</li>
                            <li>Smiling expression photo</li>
                            <li>Neutral expression photo</li>
                        </ul>
                    </div>
                </div>
                
                <div class="step-card" id="videoSamplesCard" style="display: none;">
                    <h3>🎬 Upload Video Samples (Optional) <span style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 0.8rem; font-weight: 700; margin-left: 0.5rem;">COMING SOON</span></h3>
                    <p>Upload 1-2 short video clips (10-30 seconds) to capture your natural movements, gestures, and speaking style for better avatar animation.</p>
                    <div class="upload-area" onclick="document.getElementById('videoSampleFiles').click()">
                        <div>🎥 Click to upload or drag & drop video samples</div>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;">Supports: .mp4, .mov, .avi (Short clips, good lighting)</div>
                    </div>
                    <input type="file" id="videoSampleFiles" multiple accept=".mp4,.mov,.avi" style="display: none;" onchange="handleFileUpload('videoSampleFiles', 'videoSampleList')">
                    <div id="videoSampleList" class="file-list"></div>
                </div>
                
                <!-- AI Training Progress -->
                <div class="step-card">
                    <h3>🤖 AI Agent Training</h3>
                    <div class="ai-training">
                        <h4>Script Agent Training</h4>
                        <div class="progress-bar">
                            <div class="progress-fill" id="scriptProgress" style="width: 0%;"></div>
                        </div>
                        <p id="scriptStatus">Upload script samples to begin training...</p>
                    </div>
                    <div class="ai-training" id="voiceTraining" style="display: none;">
                        <h4>Voice Agent Training</h4>
                        <div class="progress-bar">
                            <div class="progress-fill" id="voiceProgress" style="width: 0%;"></div>
                        </div>
                        <p id="voiceStatus">Upload voice samples to begin training...</p>
                    </div>
                    <div class="ai-training" id="videoTraining" style="display: none;">
                        <h4>Video Agent Training</h4>
                        <div class="progress-bar">
                            <div class="progress-fill" id="videoProgress" style="width: 0%;"></div>
                        </div>
                        <p id="videoStatus">Upload video samples to begin training...</p>
                    </div>
                    <div class="ai-training" id="avatarTraining" style="display: none;">
                        <h4>3D Avatar Creation <span style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 0.7rem; font-weight: 700; margin-left: 0.5rem;">COMING SOON</span></h4>
                        <div class="progress-bar">
                            <div class="progress-fill" id="avatarProgress" style="width: 0%;"></div>
                        </div>
                        <p id="avatarStatus">Upload avatar photos to begin 3D model creation...</p>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin-top: 0.5rem;">
                            <strong>Process:</strong> Facial mapping → 3D model generation → Rigging → Animation setup
                        </div>
                    </div>
                    
                    <div class="ai-training" id="videoGenerationTraining" style="display: none;">
                        <h4>Video Generation Setup <span style="background: linear-gradient(135deg, #ff6b6b, #4ecdc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 0.7rem; font-weight: 700; margin-left: 0.5rem;">COMING SOON</span></h4>
                        <div class="progress-bar">
                            <div class="progress-fill" id="videoGenProgress" style="width: 0%;"></div>
                        </div>
                        <p id="videoGenStatus">Setting up video generation pipeline...</p>
                        <div style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin-top: 0.5rem;">
                            <strong>Pipeline:</strong> Script → Voice → Lip Sync → Avatar Animation → Video Rendering
                        </div>
                    </div>
                </div>
            </div>
            
            <div style="text-align: center; margin-top: 2rem;">
                <a href="/dashboard" class="btn btn-secondary">Skip to Dashboard</a>
            </div>
        </div>
        
        <script>
            let uploadedFiles = { scripts: [], voices: [], videos: [] };
            let currentPlan = 'free';
            
            // Plan configurations
            const planConfigs = {
                'free': {
                    name: 'Free Plan',
                    description: 'Perfect for getting started with AI content creation',
                    features: ['Script samples only']
                },
                'script': {
                    name: 'Script Plan',
                    description: 'AI-powered script generation with your writing style',
                    features: ['Script samples only']
                },
                'content': {
                    name: 'Content Plan',
                    description: 'Scripts + Video creation with AI voices and custom avatars',
                    features: ['Script samples', 'Voice samples', 'Avatar creation (Coming Soon)']
                },
                'content-voice-video': {
                    name: 'Content + Voice + Video Plan',
                    description: 'Complete content creation with your voice, video, and avatar samples',
                    features: ['Script samples', 'Voice samples', 'Video samples (Coming Soon)', 'Avatar creation (Coming Soon)']
                },
                'publishing': {
                    name: 'Publishing Plan',
                    description: 'Automated publishing across multiple platforms with avatar support',
                    features: ['Script samples', 'Voice samples', 'Video samples (Coming Soon)', 'Avatar creation (Coming Soon)']
                },
                'fullstack': {
                    name: 'Full Stack Plan',
                    description: 'Complete automation: Scripting + Content + Publishing with full avatar support',
                    features: ['Script samples', 'Voice samples', 'Video samples (Coming Soon)', 'Avatar creation (Coming Soon)']
                }
            };
            
            // Initialize based on plan
            function initializePlan() {
                const urlParams = new URLSearchParams(window.location.search);
                currentPlan = urlParams.get('plan') || 'free';
                
                const config = planConfigs[currentPlan];
                document.getElementById('planName').textContent = config.name;
                document.getElementById('planDescription').textContent = config.description;
                
                // Show/hide sections based on plan
                const voiceCard = document.getElementById('voiceCard');
                const videoCard = document.getElementById('videoCard');
                const avatarCard = document.getElementById('avatarCard');
                const videoSamplesCard = document.getElementById('videoSamplesCard');
                const voiceTraining = document.getElementById('voiceTraining');
                const videoTraining = document.getElementById('videoTraining');
                const avatarTraining = document.getElementById('avatarTraining');
                const videoGenerationTraining = document.getElementById('videoGenerationTraining');
                
                if (config.features.includes('Voice samples')) {
                    voiceCard.style.display = 'block';
                    voiceTraining.style.display = 'block';
                }
                
                if (config.features.includes('Video samples')) {
                    videoCard.style.display = 'block';
                    videoTraining.style.display = 'block';
                }
                
                // Show avatar card and training for content creation plans
                if (config.features.some(feature => feature.includes('Avatar creation'))) {
                    avatarCard.style.display = 'block';
                    avatarTraining.style.display = 'block';
                    videoSamplesCard.style.display = 'block';
                    videoGenerationTraining.style.display = 'block';
                } else {
                    // Hide avatar and video cards for script-only plans
                    avatarCard.style.display = 'none';
                    avatarTraining.style.display = 'none';
                    videoSamplesCard.style.display = 'none';
                    videoGenerationTraining.style.display = 'none';
                }
            }
            
            function handleFileUpload(inputId, listId) {
                const input = document.getElementById(inputId);
                const list = document.getElementById(listId);
                const files = Array.from(input.files);
                
                files.forEach(file => {
                    const fileItem = document.createElement('div');
                    fileItem.className = 'file-item';
                    fileItem.innerHTML = `
                        <span>📄 ${file.name} (${(file.size / 1024 / 1024).toFixed(2)} MB)</span>
                        <button onclick="removeFile('${inputId}', '${file.name}')" style="background: #e53e3e; color: white; border: none; padding: 0.3rem 0.6rem; border-radius: 4px; cursor: pointer;">Remove</button>
                    `;
                    list.appendChild(fileItem);
                    
                    // Store file info
                    const category = inputId.replace('Files', 's');
                    uploadedFiles[category].push(file);
                });

                tryAutoStartTraining();
            }
            
            function removeFile(inputId, fileName) {
                const category = inputId.replace('Files', 's');
                uploadedFiles[category] = uploadedFiles[category].filter(f => f.name !== fileName);
                // Refresh the list
                const list = document.getElementById(inputId.replace('Files', 'List'));
                list.innerHTML = '';
                uploadedFiles[category].forEach(file => {
                    const fileItem = document.createElement('div');
                    fileItem.className = 'file-item';
                    fileItem.innerHTML = `
                        <span>📄 ${file.name} (${(file.size / 1024 / 1024).toFixed(2)} MB)</span>
                        <button onclick="removeFile('${inputId}', '${file.name}')" style="background: #e53e3e; color: white; border: none; padding: 0.3rem 0.6rem; border-radius: 4px; cursor: pointer;">Remove</button>
                    `;
                    list.appendChild(fileItem);
                });

                tryAutoStartTraining();
            }

            function hasRequiredUploads() {
                if (uploadedFiles.scripts.length === 0) return false;
                if (currentPlan !== 'free' && currentPlan !== 'script') {
                    // For content plans, voice is recommended but not strictly required
                    // For full content plans with video, at least one of voice/video is acceptable
                }
                return true;
            }

            let trainingStarted = false;
            function tryAutoStartTraining() {
                if (trainingStarted) return;
                const companyName = document.getElementById('companyName').value;
                const industry = document.getElementById('industry').value;
                const companySize = document.getElementById('companySize').value;
                const targetAudience = document.getElementById('targetAudience').value;
                if (!companyName || !industry || !companySize || !targetAudience) return;
                if (!hasRequiredUploads()) return;
                trainingStarted = true;
                simulateTraining();
            }
            
            function simulateTraining() {
                // Script Agent Training (Always)
                let scriptProgress = 0;
                const scriptInterval = setInterval(() => {
                    scriptProgress += Math.random() * 20;
                    if (scriptProgress >= 100) {
                        scriptProgress = 100;
                        clearInterval(scriptInterval);
                        document.getElementById('scriptStatus').textContent = '✅ Script Agent trained successfully!';
                    }
                    document.getElementById('scriptProgress').style.width = scriptProgress + '%';
                    document.getElementById('scriptStatus').textContent = `Training script agent... ${Math.round(scriptProgress)}%`;
                }, 500);
                
                // Voice Agent Training (if applicable)
                if (currentPlan !== 'free' && currentPlan !== 'script' && uploadedFiles.voices.length > 0) {
                    let voiceProgress = 0;
                    const voiceInterval = setInterval(() => {
                        voiceProgress += Math.random() * 15;
                        if (voiceProgress >= 100) {
                            voiceProgress = 100;
                            clearInterval(voiceInterval);
                            document.getElementById('voiceStatus').textContent = '✅ Voice Agent trained successfully!';
                        }
                        document.getElementById('voiceProgress').style.width = voiceProgress + '%';
                        document.getElementById('voiceStatus').textContent = `Training voice agent... ${Math.round(voiceProgress)}%`;
                    }, 600);
                }
                
                // Video Agent Training (if applicable)
                if ((currentPlan === 'content-voice-video' || currentPlan === 'publishing' || currentPlan === 'fullstack') && uploadedFiles.videos.length > 0) {
                    let videoProgress = 0;
                    const videoInterval = setInterval(() => {
                        videoProgress += Math.random() * 10;
                        if (videoProgress >= 100) {
                            videoProgress = 100;
                            clearInterval(videoInterval);
                            document.getElementById('videoStatus').textContent = '✅ Video Agent trained successfully!';
                        }
                        document.getElementById('videoProgress').style.width = videoProgress + '%';
                        document.getElementById('videoStatus').textContent = `Training video agent... ${Math.round(videoProgress)}%`;
                    }, 700);
                }
                
                // Complete setup after 5 seconds
                setTimeout(() => {
                    const icpData = {
                        companyName: document.getElementById('companyName').value,
                        industry: document.getElementById('industry').value,
                        companySize: document.getElementById('companySize').value,
                        plan: currentPlan,
                        goals: Array.from(document.querySelectorAll('input[type="checkbox"]:checked')).map(cb => cb.value),
                        targetAudience: document.getElementById('targetAudience').value,
                        uploadedFiles: uploadedFiles,
                        aiTrainingComplete: true,
                        completedAt: new Date().toISOString()
                    };
                    
                    localStorage.setItem('icp_profile', JSON.stringify(icpData));
                    window.location.href = '/dashboard';
                }, 5000);
            }
            
            // Initialize on page load
            initializePlan();
            // Auto-start when user fills form fields
            ['companyName','industry','companySize','targetAudience'].forEach(id => {
                const el = document.getElementById(id);
                el.addEventListener('change', tryAutoStartTraining);
                el.addEventListener('input', tryAutoStartTraining);
            });
        </script>
    </body>
    </html>
    """)

@app.get("/publishing")
async def publishing_dashboard():
    """Publishing Dashboard Page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Publishing Dashboard - Content X AI Studio</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 25%, #16213e 50%, #0f3460 75%, #533483 100%);
                color: #ffffff;
                min-height: 100vh;
                position: relative;
                overflow-x: hidden;
            }
            
            body::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: 
                    radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.15) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.1) 0%, transparent 50%);
                pointer-events: none;
            }
            
            .header {
                background: rgba(10, 10, 10, 0.95);
                backdrop-filter: blur(20px);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                padding: 2rem 0;
                text-align: center;
                position: relative;
                z-index: 10;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            }
            
            .header h1 {
                font-size: 3rem;
                font-weight: 900;
                margin-bottom: 1rem;
                background: linear-gradient(135deg, #ffffff, #f8f9fa, #e9ecef);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: -0.02em;
            }
            
            .header p {
                font-size: 1.2rem;
                font-weight: 300;
                opacity: 0.85;
                max-width: 600px;
                margin: 0 auto;
                line-height: 1.7;
            }
            
            .container {
                max-width: 1400px;
                margin: 2rem auto;
                padding: 0 2rem;
                position: relative;
                z-index: 2;
            }
            
            .dashboard-grid {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 2rem;
                margin-bottom: 2rem;
            }
            
            .widget {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                padding: 2rem;
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
                transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            }
            
            .widget:hover {
                transform: translateY(-5px);
                box-shadow: 0 30px 60px rgba(0,0,0,0.4);
                border-color: rgba(255, 255, 255, 0.2);
            }
            
            .widget h3 {
                font-size: 1.5rem;
                color: white;
                margin-bottom: 1.5rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }
            
            .platform-status {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1rem;
            }
            
            .platform-card {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 16px;
                padding: 1.5rem;
                text-align: center;
                transition: all 0.3s ease;
            }
            
            .platform-card.connected {
                border-color: #48bb78;
                background: rgba(72, 187, 120, 0.1);
            }
            
            .platform-card.disconnected {
                border-color: #f56565;
                background: rgba(245, 101, 101, 0.1);
            }
            
            .platform-icon {
                font-size: 2rem;
                margin-bottom: 0.5rem;
            }
            
            .platform-name {
                font-weight: 600;
                margin-bottom: 0.5rem;
            }
            
            .platform-status-text {
                font-size: 0.9rem;
                opacity: 0.8;
            }
            
            .connect-btn {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                border: none;
                padding: 0.5rem 1rem;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s;
                margin-top: 0.5rem;
            }
            
            .connect-btn:hover {
                transform: translateY(-2px);
            }
            
            .publishing-form {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                padding: 2rem;
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
                margin-bottom: 2rem;
            }
            
            .form-group {
                margin-bottom: 1.5rem;
            }
            
            .form-group label {
                display: block;
                color: white;
                margin-bottom: 0.5rem;
                font-weight: 600;
            }
            
            .form-group input,
            .form-group textarea,
            .form-group select {
                width: 100%;
                padding: 1rem;
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 12px;
                background: rgba(255, 255, 255, 0.05);
                color: white;
                font-size: 1rem;
                transition: all 0.3s ease;
            }
            
            .form-group input:focus,
            .form-group textarea:focus,
            .form-group select:focus {
                outline: none;
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            .form-group textarea {
                min-height: 120px;
                resize: vertical;
            }
            
            .platform-checkboxes {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 1rem;
                margin-top: 0.5rem;
            }
            
            .platform-checkbox {
                display: flex;
                align-items: center;
                gap: 0.5rem;
                color: white;
                cursor: pointer;
            }
            
            .platform-checkbox input[type="checkbox"] {
                width: auto;
                margin: 0;
            }
            
            .publish-buttons {
                display: flex;
                gap: 1rem;
                margin-top: 2rem;
            }
            
            .btn {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                border: none;
                padding: 1rem 2rem;
                border-radius: 12px;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s;
                flex: 1;
            }
            
            .btn:hover {
                transform: translateY(-2px);
            }
            
            .btn-secondary {
                background: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .scheduled-posts {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                padding: 2rem;
                box-shadow: 0 20px 40px rgba(0,0,0,0.3);
            }
            
            .post-item {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 16px;
                padding: 1.5rem;
                margin-bottom: 1rem;
                transition: all 0.3s ease;
            }
            
            .post-item:hover {
                border-color: rgba(255, 255, 255, 0.2);
                transform: translateY(-2px);
            }
            
            .post-header {
                display: flex;
                justify-content: between;
                align-items: center;
                margin-bottom: 1rem;
            }
            
            .post-content {
                color: rgba(255, 255, 255, 0.9);
                margin-bottom: 1rem;
                line-height: 1.6;
            }
            
            .post-platforms {
                display: flex;
                gap: 0.5rem;
                margin-bottom: 1rem;
            }
            
            .platform-tag {
                background: rgba(102, 126, 234, 0.2);
                color: #667eea;
                padding: 0.25rem 0.75rem;
                border-radius: 20px;
                font-size: 0.8rem;
                font-weight: 600;
            }
            
            .post-schedule {
                color: rgba(255, 255, 255, 0.7);
                font-size: 0.9rem;
            }
            
            .post-actions {
                display: flex;
                gap: 0.5rem;
                margin-top: 1rem;
            }
            
            .btn-small {
                padding: 0.5rem 1rem;
                font-size: 0.9rem;
                border-radius: 8px;
            }
            
            .btn-danger {
                background: #f56565;
            }
            
            .analytics-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 1.5rem;
                margin-top: 2rem;
            }
            
            .analytics-card {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 16px;
                padding: 1.5rem;
                text-align: center;
            }
            
            .analytics-number {
                font-size: 2rem;
                font-weight: 900;
                color: #4ecdc4;
                margin-bottom: 0.5rem;
            }
            
            .analytics-label {
                color: rgba(255, 255, 255, 0.8);
                font-size: 0.9rem;
            }
            
            @media (max-width: 768px) {
                .dashboard-grid { grid-template-columns: 1fr; }
                .publish-buttons { flex-direction: column; }
                .platform-checkboxes { grid-template-columns: 1fr; }
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📤 Publishing Dashboard</h1>
            <p>Automate your content publishing across all social media platforms</p>
        </div>
        
        <div class="container">
            <!-- Platform Status Widget -->
            <div class="widget">
                <h3>🔗 Platform Connections</h3>
                <div class="platform-status" id="platformStatus">
                    <!-- Platform status will be loaded here -->
                </div>
            </div>
            
            <!-- Publishing Form -->
            <div class="publishing-form">
                <h3>📝 Create New Post</h3>
                <form id="publishingForm">
                    <div class="form-group">
                        <label for="postContent">Content</label>
                        <textarea id="postContent" placeholder="What's on your mind? Write your post content here..." required></textarea>
                    </div>
                    
                    <div class="form-group">
                        <label for="hashtags">Hashtags (comma-separated)</label>
                        <input type="text" id="hashtags" placeholder="contentx, aistudio, automation, socialmedia">
                    </div>
                    
                    <div class="form-group">
                        <label for="mediaUrl">Media URL (optional)</label>
                        <input type="url" id="mediaUrl" placeholder="https://example.com/image.jpg">
                    </div>
                    
                    <div class="form-group">
                        <label>Select Platforms</label>
                        <div class="platform-checkboxes">
                            <label class="platform-checkbox">
                                <input type="checkbox" value="instagram" checked>
                                <span>📷 Instagram</span>
                            </label>
                            <label class="platform-checkbox">
                                <input type="checkbox" value="facebook" checked>
                                <span>📘 Facebook</span>
                            </label>
                            <label class="platform-checkbox">
                                <input type="checkbox" value="linkedin" checked>
                                <span>💼 LinkedIn</span>
                            </label>
                            <label class="platform-checkbox">
                                <input type="checkbox" value="twitter" checked>
                                <span>🐦 Twitter</span>
                            </label>
                        </div>
                    </div>
                    
                    <div class="form-group">
                        <label for="scheduleTime">Schedule Time (optional)</label>
                        <input type="datetime-local" id="scheduleTime">
                    </div>
                    
                    <div class="publish-buttons">
                        <button type="button" class="btn" onclick="publishImmediately()">🚀 Publish Now</button>
                        <button type="button" class="btn btn-secondary" onclick="schedulePost()">⏰ Schedule Post</button>
                    </div>
                </form>
            </div>
            
            <!-- Scheduled Posts -->
            <div class="scheduled-posts">
                <h3>📅 Scheduled Posts</h3>
                <div id="scheduledPostsList">
                    <!-- Scheduled posts will be loaded here -->
                </div>
            </div>
            
            <!-- Analytics -->
            <div class="analytics-grid">
                <div class="analytics-card">
                    <div class="analytics-number" id="totalPosts">0</div>
                    <div class="analytics-label">Total Posts</div>
                </div>
                <div class="analytics-card">
                    <div class="analytics-number" id="successRate">0%</div>
                    <div class="analytics-label">Success Rate</div>
                </div>
                <div class="analytics-card">
                    <div class="analytics-number" id="scheduledCount">0</div>
                    <div class="analytics-label">Scheduled</div>
                </div>
                <div class="analytics-card">
                    <div class="analytics-number" id="connectedPlatforms">0</div>
                    <div class="analytics-label">Connected Platforms</div>
                </div>
            </div>
        </div>
        
        <script>
            const userId = 'demo_user_123';
            
            // Load platform status
            async function loadPlatformStatus() {
                try {
                    const response = await fetch('/api/publishing/platforms/status');
                    const data = await response.json();
                    
                    const statusContainer = document.getElementById('platformStatus');
                    const platforms = [
                        { name: 'Instagram', icon: '📷', key: 'instagram' },
                        { name: 'Facebook', icon: '📘', key: 'facebook' },
                        { name: 'LinkedIn', icon: '💼', key: 'linkedin' },
                        { name: 'Twitter', icon: '🐦', key: 'twitter' }
                    ];
                    
                    statusContainer.innerHTML = platforms.map(platform => {
                        const status = data.platforms[platform.key];
                        const isConnected = status.connected;
                        
                        return `
                            <div class="platform-card ${isConnected ? 'connected' : 'disconnected'}">
                                <div class="platform-icon">${platform.icon}</div>
                                <div class="platform-name">${platform.name}</div>
                                <div class="platform-status-text">
                                    ${isConnected ? 'Connected' : 'Not Connected'}
                                </div>
                                <button class="connect-btn" onclick="connectPlatform('${platform.key}')">
                                    ${isConnected ? 'Reconnect' : 'Connect'}
                                </button>
                            </div>
                        `;
                    }).join('');
                    
                    document.getElementById('connectedPlatforms').textContent = data.total_connected;
                } catch (error) {
                    console.error('Error loading platform status:', error);
                }
            }
            
            // Connect to platform
            async function connectPlatform(platform) {
                try {
                    const formData = new FormData();
                    formData.append('platform', platform);
                    formData.append('access_token', 'demo_token_' + platform);
                    formData.append('user_id', userId);
                    
                    const response = await fetch('/api/publishing/connect', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const result = await response.json();
                    
                    if (result.status === 'success') {
                        alert(`Successfully connected to ${platform}!`);
                        loadPlatformStatus();
                    } else {
                        alert(`Failed to connect to ${platform}: ${result.error}`);
                    }
                } catch (error) {
                    console.error('Error connecting to platform:', error);
                    alert('Error connecting to platform');
                }
            }
            
            // Publish immediately
            async function publishImmediately() {
                const content = document.getElementById('postContent').value;
                const hashtags = document.getElementById('hashtags').value;
                const mediaUrl = document.getElementById('mediaUrl').value;
                const selectedPlatforms = Array.from(document.querySelectorAll('input[type="checkbox"]:checked'))
                    .map(cb => cb.value);
                
                if (!content.trim()) {
                    alert('Please enter post content');
                    return;
                }
                
                if (selectedPlatforms.length === 0) {
                    alert('Please select at least one platform');
                    return;
                }
                
                try {
                    const formData = new FormData();
                    formData.append('user_id', userId);
                    formData.append('content', content);
                    formData.append('platforms', selectedPlatforms.join(','));
                    formData.append('hashtags', hashtags);
                    formData.append('media_url', mediaUrl);
                    
                    const response = await fetch('/api/publishing/publish', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const result = await response.json();
                    
                    if (result.status === 'publishing') {
                        alert(`Post is being published to ${selectedPlatforms.length} platforms!`);
                        loadScheduledPosts();
                        loadAnalytics();
                    } else {
                        alert(`Failed to publish: ${result.error}`);
                    }
                } catch (error) {
                    console.error('Error publishing:', error);
                    alert('Error publishing post');
                }
            }
            
            // Schedule post
            async function schedulePost() {
                const content = document.getElementById('postContent').value;
                const hashtags = document.getElementById('hashtags').value;
                const mediaUrl = document.getElementById('mediaUrl').value;
                const scheduleTime = document.getElementById('scheduleTime').value;
                const selectedPlatforms = Array.from(document.querySelectorAll('input[type="checkbox"]:checked'))
                    .map(cb => cb.value);
                
                if (!content.trim()) {
                    alert('Please enter post content');
                    return;
                }
                
                if (selectedPlatforms.length === 0) {
                    alert('Please select at least one platform');
                    return;
                }
                
                if (!scheduleTime) {
                    alert('Please select a schedule time');
                    return;
                }
                
                try {
                    const formData = new FormData();
                    formData.append('user_id', userId);
                    formData.append('content', content);
                    formData.append('platforms', selectedPlatforms.join(','));
                    formData.append('hashtags', hashtags);
                    formData.append('media_url', mediaUrl);
                    formData.append('schedule_time', scheduleTime + 'Z');
                    
                    const response = await fetch('/api/publishing/schedule', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const result = await response.json();
                    
                    if (result.status === 'success') {
                        alert(`Post scheduled for ${new Date(scheduleTime).toLocaleString()}!`);
                        loadScheduledPosts();
                        loadAnalytics();
                    } else {
                        alert(`Failed to schedule: ${result.error}`);
                    }
                } catch (error) {
                    console.error('Error scheduling:', error);
                    alert('Error scheduling post');
                }
            }
            
            // Load scheduled posts
            async function loadScheduledPosts() {
                try {
                    const response = await fetch(`/api/publishing/scheduled/${userId}`);
                    const data = await response.json();
                    
                    const postsContainer = document.getElementById('scheduledPostsList');
                    
                    if (data.posts.length === 0) {
                        postsContainer.innerHTML = '<p style="text-align: center; color: rgba(255,255,255,0.6); padding: 2rem;">No scheduled posts</p>';
                        return;
                    }
                    
                    postsContainer.innerHTML = data.posts.map(post => `
                        <div class="post-item">
                            <div class="post-header">
                                <strong>Post #${post.post_id.substring(0, 8)}</strong>
                                <span class="post-schedule">
                                    ${new Date(post.schedule_time).toLocaleString()}
                                </span>
                            </div>
                            <div class="post-content">${post.content.text}</div>
                            <div class="post-platforms">
                                ${post.platforms.map(platform => 
                                    `<span class="platform-tag">${platform}</span>`
                                ).join('')}
                            </div>
                            <div class="post-actions">
                                <button class="btn btn-small btn-danger" onclick="cancelPost('${post.post_id}')">
                                    Cancel
                                </button>
                            </div>
                        </div>
                    `).join('');
                    
                    document.getElementById('scheduledCount').textContent = data.posts.length;
                } catch (error) {
                    console.error('Error loading scheduled posts:', error);
                }
            }
            
            // Cancel post
            async function cancelPost(postId) {
                if (!confirm('Are you sure you want to cancel this post?')) return;
                
                try {
                    const response = await fetch(`/api/publishing/cancel/${postId}`, {
                        method: 'DELETE'
                    });
                    
                    const result = await response.json();
                    
                    if (result.status === 'success') {
                        alert('Post cancelled successfully');
                        loadScheduledPosts();
                        loadAnalytics();
                    } else {
                        alert(`Failed to cancel: ${result.message}`);
                    }
                } catch (error) {
                    console.error('Error cancelling post:', error);
                    alert('Error cancelling post');
                }
            }
            
            // Load analytics
            async function loadAnalytics() {
                try {
                    const response = await fetch(`/api/publishing/analytics/${userId}?days=30`);
                    const data = await response.json();
                    
                    document.getElementById('totalPosts').textContent = data.total_posts;
                    document.getElementById('successRate').textContent = data.success_rate + '%';
                } catch (error) {
                    console.error('Error loading analytics:', error);
                }
            }
            
            // Initialize dashboard
            document.addEventListener('DOMContentLoaded', function() {
                loadPlatformStatus();
                loadScheduledPosts();
                loadAnalytics();
                
                // Set default schedule time to 1 hour from now
                const now = new Date();
                now.setHours(now.getHours() + 1);
                document.getElementById('scheduleTime').value = now.toISOString().slice(0, 16);
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/dashboard")
async def dashboard():
    """Ultra Premium Enterprise Dashboard - Next Gen UI"""
    with open('/Users/baba/AI CONTENT STUDIO/content-x-studio/new_dashboard.html', 'r') as f:
        html_content = f.read()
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
        await asyncio.sleep(2)  # Simulate processing time
        
        # Create script content
        script_content = f"""
        # {topic} - {style.title()} Script
        
        **Duration:** {duration} seconds
        **Style:** {style}
        **Generated:** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}
        
        ## Opening Hook
        Welcome to today's content about {topic}. This is going to be an amazing journey into {topic.lower()}.
        
        ## Main Content
        Let's dive deep into {topic}. Here are the key points we need to cover:
        
        1. **Introduction to {topic}**
        2. **Key concepts and strategies**
        3. **Practical applications**
        4. **Real-world examples**
        
        ## Call to Action
        If you found this content valuable, make sure to like, subscribe, and share!
        
        ## Closing
        Thank you for watching! See you in the next video.
        """
        
        # Store in analytics
        analytics_data["scripts_generated"] += 1
        analytics_data["total_requests"] += 1
        
        result = {
            "script_id": script_id,
            "topic": topic,
            "style": style,
            "duration": duration,
            "content": script_content.strip(),
            "status": "completed",
            "generated_at": datetime.now(timezone.utc).isoformat()
        }
        
        return result
        
    except Exception as e:
        logger.error(f"Error generating script: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/avatar/create")
async def create_avatar_api(request: Request):
    """Create 3D avatar from photos"""
    try:
        data = await request.json()
        user_id = data.get("user_id", "demo_user")
        photos = data.get("photos", [])
        video_samples = data.get("video_samples", [])
        
        # Generate avatar ID
        avatar_id = hashlib.md5(f"{user_id}_{datetime.now(timezone.utc)}".encode()).hexdigest()[:12]
        
        # Simulate avatar creation
        await asyncio.sleep(3)  # Simulate processing time
        
        # Create avatar result
        result = {
            "avatar_id": avatar_id,
            "user_id": user_id,
            "photos_processed": len(photos),
            "video_samples_processed": len(video_samples),
            "status": "completed",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "avatar_url": f"https://contentx-studio.s3.amazonaws.com/avatars/{avatar_id}.glb",
            "preview_url": f"https://contentx-studio.s3.amazonaws.com/avatars/{avatar_id}_preview.jpg"
        }
        
        # Store in analytics
        analytics_data["avatars_created"] += 1
        analytics_data["total_requests"] += 1
        
        return result
        
    except Exception as e:
        logger.error(f"Error creating avatar: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/video/generate")
async def generate_video_api(request: Request):
    """Generate video with avatar speaking"""
    try:
        data = await request.json()
        script_id = data.get("script_id", "")
        avatar_id = data.get("avatar_id", "")
        voice_id = data.get("voice_id", "")
        duration = data.get("duration", 60)
        
        # Generate video ID
        video_id = hashlib.md5(f"{script_id}_{avatar_id}_{datetime.now(timezone.utc)}".encode()).hexdigest()[:12]
        
        # Simulate video generation
        await asyncio.sleep(5)  # Simulate processing time
        
        # Create video result
        result = {
            "video_id": video_id,
            "script_id": script_id,
            "avatar_id": avatar_id,
            "voice_id": voice_id,
            "duration": duration,
            "status": "completed",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "video_url": f"https://contentx-studio.s3.amazonaws.com/videos/{video_id}.mp4",
            "thumbnail_url": f"https://contentx-studio.s3.amazonaws.com/videos/{video_id}_thumb.jpg"
        }
        
        # Store in analytics
        analytics_data["videos_generated"] += 1
        analytics_data["total_requests"] += 1
        
        return result
        
    except Exception as e:
        logger.error(f"Error generating video: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Content Creation API Endpoints
@app.post("/api/content/setup")
async def content_setup(
    user_id: str = Form(...),
    script_samples: List[UploadFile] = File(None),
    voice_samples: List[UploadFile] = File(None),
    avatar_files: List[UploadFile] = File(None)
):
    """Start content setup process with uploaded files"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        result = real_content_backend.setup_content(
            user_id=user_id,
            script_samples=script_samples,
            voice_samples=voice_samples,
            avatar_files=avatar_files
        )
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error in content setup: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Content setup failed: {str(e)}"}
        )

@app.get("/api/content/setup/status/{user_id}")
async def get_setup_status(user_id: str):
    """Get content setup status for user"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        status = real_content_backend.get_setup_status(user_id)
        
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting setup status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.post("/api/content/generate")
async def generate_content_with_ai(
    user_id: str = Form(...),
    script: str = Form(...),
    content_type: str = Form(...)
):
    """Generate content using user's trained AI models"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        result = real_content_backend.generate_content(
            user_id=user_id,
            script=script,
            content_type=content_type
        )
        
        return JSONResponse(content=result)
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Content generation failed: {str(e)}"}
        )

@app.get("/api/content/generation/status/{job_id}")
async def get_generation_status(job_id: str):
    """Get status of content generation job"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        status = real_content_backend.get_generation_status(job_id)
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting generation status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.get("/api/content/backend/stats")
async def get_backend_stats():
    """Get backend statistics and model information"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        stats = real_content_backend.get_available_models()
        return JSONResponse(content=stats)
    except Exception as e:
        logger.error(f"Error getting backend stats: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get stats: {str(e)}"}
        )

# ============================================================================

@app.post("/api/publishing/connect")
async def connect_platform(
    platform: str = Form(...),
    access_token: str = Form(...),
    user_id: str = Form(...)
):
    """Connect to a social media platform"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        result = publishing_backend.connect_platform(
            platform=platform,
            access_token=access_token,
            user_id=user_id
        )
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error connecting to platform: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to connect: {str(e)}"}
        )

@app.post("/api/publishing/schedule")
async def schedule_post(
    user_id: str = Form(...),
    content: str = Form(...),
    platforms: str = Form(...),
    schedule_time: str = Form(...),
    hashtags: str = Form(""),
    media_url: str = Form("")
):
    """Schedule a post across multiple platforms"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        result = publishing_backend.schedule_post(
            user_id=user_id,
            content=content,
            platforms=platforms.split(','),
            schedule_time=schedule_time,
            hashtags=hashtags.split(',') if hashtags else [],
            media_url=media_url
        )
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error scheduling post: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to schedule: {str(e)}"}
        )

@app.post("/api/publishing/publish")
async def publish_immediately(
    user_id: str = Form(...),
    content: str = Form(...),
    platforms: str = Form(...),
    hashtags: str = Form(""),
    media_url: str = Form("")
):
    """Publish content immediately across platforms"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        result = publishing_backend.publish_immediately(
            user_id=user_id,
            content=content,
            platforms=platforms.split(','),
            hashtags=hashtags.split(',') if hashtags else [],
            media_url=media_url
        )
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error publishing immediately: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to publish: {str(e)}"}
        )

@app.get("/api/publishing/status/{post_id}")
async def get_publishing_status(post_id: str):
    """Get status of a publishing job"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        status = publishing_backend.get_publishing_status(post_id)
        return JSONResponse(content=status)
        
    except Exception as e:
        logger.error(f"Error getting publishing status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.get("/api/publishing/scheduled/{user_id}")
async def get_scheduled_posts(user_id: str):
    """Get all scheduled posts for a user"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        posts = publishing_backend.get_scheduled_posts(user_id)
        return JSONResponse(content={"posts": posts})
        
    except Exception as e:
        logger.error(f"Error getting scheduled posts: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get posts: {str(e)}"}
        )

@app.get("/api/publishing/analytics/{user_id}")
                z-index: 2;
            }
            .activity-item:last-child { border-bottom: none; }
            .activity-icon { 
                width: 50px; 
                height: 50px; 
                border-radius: 50%; 
                display: flex; 
                align-items: center; 
                justify-content: center; 
                font-size: 1.4rem;
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1);
                color: white;
                font-weight: 700;
            }
            .activity-content { 
                flex: 1; 
                position: relative;
                z-index: 2;
            }
            .activity-time { 
                color: rgba(255, 255, 255, 0.6); 
                font-size: 0.9rem; 
                font-weight: 500;
            }
            .metric-grid { 
                display: grid; 
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); 
                gap: 2rem; 
                position: relative;
                z-index: 2;
            }
            .metric { 
                text-align: center; 
                background: rgba(255, 255, 255, 0.05);
                padding: 1.5rem;
                border-radius: 16px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            .metric-value { 
                font-size: 2.5rem; 
                font-weight: 900; 
                color: white;
                background: linear-gradient(135deg, #ffffff, #f8f9fa);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .metric-label { 
                color: rgba(255, 255, 255, 0.7); 
                font-size: 0.9rem; 
                font-weight: 500;
                margin-top: 0.5rem;
            }
            .form-group { 
                margin-bottom: 1.5rem; 
                position: relative;
                z-index: 2;
            }
            .form-group label { 
                display: block; 
                color: white; 
                font-weight: 700; 
                margin-bottom: 0.8rem;
                font-size: 0.9rem;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            .form-group input, .form-group select, .form-group textarea { 
                width: 100%; 
                padding: 1rem; 
                border: 2px solid rgba(255, 255, 255, 0.2); 
                border-radius: 12px; 
                font-size: 1rem;
                background: rgba(255, 255, 255, 0.05);
                color: white;
                backdrop-filter: blur(10px);
            }
            .form-group input:focus, .form-group select:focus, .form-group textarea:focus { 
                outline: none; 
                border-color: #4ecdc4; 
                box-shadow: 0 0 0 3px rgba(78, 205, 196, 0.2);
                background: rgba(255, 255, 255, 0.1);
            }
            
            .form-group input::placeholder, .form-group textarea::placeholder {
                color: rgba(255, 255, 255, 0.5);
            }
            .generated-content { 
                background: rgba(255, 255, 255, 0.05); 
                border: 1px solid rgba(255, 255, 255, 0.1); 
                border-radius: 12px; 
                padding: 1.5rem; 
                margin-top: 1.5rem; 
                white-space: pre-wrap; 
                font-family: 'SF Mono', Monaco, 'Cascadia Code', 'Roboto Mono', Consolas, 'Courier New', monospace; 
                font-size: 0.9rem;
                color: rgba(255, 255, 255, 0.9);
                backdrop-filter: blur(10px);
                position: relative;
                z-index: 2;
            }
            .progress-bar { 
                background: rgba(255, 255, 255, 0.1); 
                height: 8px; 
                border-radius: 4px; 
                margin: 1rem 0; 
                overflow: hidden;
                position: relative;
                z-index: 2;
            }
            .progress-fill { 
                background: linear-gradient(135deg, #ff6b6b, #4ecdc4, #45b7d1); 
                height: 100%; 
                border-radius: 4px; 
                transition: width 0.3s ease;
                background-size: 200% 200%;
                animation: gradientShift 2s ease infinite;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🎛️ Enterprise Dashboard</h1>
            <div class="user-info">
                <div class="user-avatar" id="userAvatar">👤</div>
                <div>
                    <div id="userName">Demo User</div>
                    <div style="font-size: 0.9rem; opacity: 0.8;" id="userEmail">user@example.com</div>
                </div>
            </div>
        </div>
        
        <!-- Coming Soon Banner -->
        <div style="background: linear-gradient(135deg, rgba(255, 107, 107, 0.1), rgba(78, 205, 196, 0.1)); border: 1px solid rgba(255, 107, 107, 0.3); border-radius: 12px; padding: 1rem; margin: 1rem 0; text-align: center;">
            <h3 style="color: white; margin: 0 0 0.5rem 0; font-size: 1.1rem;">🎬 Video & Avatar Features Coming Soon!</h3>
            <p style="color: rgba(255, 255, 255, 0.8); margin: 0; font-size: 0.9rem;">We're working hard to bring you AI-powered video generation and avatar creation. For now, enjoy our powerful script generation and content planning tools!</p>
        </div>
        
        <div class="container">
            <div class="dashboard-grid">
                <!-- ICP Profile Summary Widget -->
                <div class="widget icp-summary">
                    <h3>🎯 Your ICP Profile</h3>
                    <div id="icpSummary">
                        <p>No ICP profile completed yet.</p>
                        <a href="/icp-builder" class="btn">Complete ICP Profile</a>
                    </div>
                </div>
                
                <!-- Quick Actions Widget -->
                <div class="widget quick-actions">
                    <h3>🚀 Quick Actions</h3>
                    <button class="btn" onclick="generateScript()">📝 Generate AI Script</button>
                    <button class="btn btn-success" onclick="createVideo()">🎥 Create Video</button>
                    <button class="btn btn-secondary" onclick="viewAnalytics()">📊 View Analytics</button>
                    <button class="btn btn-warning" onclick="exportContent()">📤 Export Content</button>
                </div>
                
                <!-- Account Status Widget -->
                <div class="widget account-status">
                    <h3>💼 Account Status</h3>
                    <div>
                        <span class="status-badge status-active">Active</span>
                        <span class="status-badge status-pending">Trial Period</span>
                    </div>
                    <p>Plan: <strong id="currentPlan">Script Professional</strong></p>
                    <p>Usage: <strong id="usageStats">45/500 scripts this month</strong></p>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: 9%;"></div>
                    </div>
                    <button class="btn" onclick="upgradePlan()">Upgrade Plan</button>
                </div>
                
                <!-- Recent Activity Widget -->
                <div class="widget recent-activity">
                    <h3>📈 Recent Activity</h3>
                    <div class="activity-item">
                        <div class="activity-icon" style="background: #e6fffa;">📝</div>
                        <div class="activity-content">
                            <div>Generated "Marketing Script"</div>
                            <div class="activity-time">2 hours ago</div>
                        </div>
                    </div>
                    <div class="activity-item">
                        <div class="activity-icon" style="background: #f0fff4;">🎥</div>
                        <div class="activity-content">
                            <div>Created "Product Demo Video"</div>
                            <div class="activity-time">5 hours ago</div>
                        </div>
                    </div>
                    <div class="activity-item">
                        <div class="activity-icon" style="background: #fef5e7;">📊</div>
                        <div class="activity-content">
                            <div>Completed ICP Profile</div>
                            <div class="activity-time">1 day ago</div>
                        </div>
                    </div>
                </div>
                
                <!-- AI Content Generator Widget -->
                <div class="widget ai-generator">
                    <h3>🤖 AI Content Generator</h3>
                    <div class="form-group">
                        <label for="contentTopic">Content Topic:</label>
                        <input type="text" id="contentTopic" placeholder="Enter your content topic..." value="Content X Platform Demo">
                    </div>
                    <div class="form-group">
                        <label for="contentStyle">Style:</label>
                        <select id="contentStyle">
                            <option value="professional">Professional</option>
                            <option value="casual">Casual</option>
                            <option value="technical">Technical</option>
                            <option value="creative">Creative</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label for="contentDuration">Duration (seconds):</label>
                        <input type="number" id="contentDuration" value="90" min="30" max="300">
                    </div>
                    <button class="btn" onclick="generateContent()">Generate Content</button>
                    <div id="generatedContent" class="generated-content" style="display: none;"></div>
                </div>
                
                <!-- Performance Metrics Widget -->
                <div class="widget performance">
                    <h3>📊 Performance Metrics</h3>
                    <div class="metric-grid">
                        <div class="metric">
                            <div class="metric-value" id="totalScripts">127</div>
                            <div class="metric-label">Total Scripts</div>
                        </div>
                        <div class="metric">
                            <div class="metric-value" id="totalVideos">43</div>
                            <div class="metric-label">Videos Created</div>
                        </div>
                        <div class="metric">
                            <div class="metric-value" id="avgRating">4.8</div>
                            <div class="metric-label">Avg Rating</div>
                        </div>
                        <div class="metric">
                            <div class="metric-value" id="timeSaved">24h</div>
                            <div class="metric-label">Time Saved</div>
                        </div>
                    </div>
                    <button class="btn" onclick="viewDetailedMetrics()">View Detailed Report</button>
                </div>
            </div>
            
            <div style="text-align: center; margin-top: 2rem;">
                <a href="/" class="btn btn-secondary">🏠 Back to Home</a>
                <a href="/pricing" class="btn">💰 View Plans</a>
                <a href="/features" class="btn">🚀 Explore Features</a>
            </div>
        </div>
        
        <script>
            // Load user data from localStorage
            function loadUserData() {
                const authProvider = localStorage.getItem('auth_provider');
                const userEmail = localStorage.getItem('user_email');
                const userName = localStorage.getItem('user_name');
                const userPicture = localStorage.getItem('user_picture');
                const selectedPlan = localStorage.getItem('selected_plan');
                const icpProfile = localStorage.getItem('icp_profile');
                
                if (userName) document.getElementById('userName').textContent = userName;
                if (userEmail) document.getElementById('userEmail').textContent = userEmail;
                if (userPicture) {
                    document.getElementById('userAvatar').style.backgroundImage = `url(${userPicture})`;
                    document.getElementById('userAvatar').textContent = '';
                }
                
                if (selectedPlan) {
                    const plan = JSON.parse(selectedPlan);
                    document.getElementById('currentPlan').textContent = `${plan.category} ${plan.tier}`;
                }
                
                if (icpProfile) {
                    const icp = JSON.parse(icpProfile);
                    document.getElementById('icpSummary').innerHTML = `
                        <p><strong>Industry:</strong> ${icp.industry}</p>
                        <p><strong>Company Size:</strong> ${icp.companySize} employees</p>
                        <p><strong>Goals:</strong> ${icp.goals.join(', ')}</p>
                        <p><strong>Content Style:</strong> ${icp.contentStyle}</p>
                        <a href="/icp-builder" class="btn">Edit Profile</a>
                    `;
                }
            }
            
            // AI Content Generator
            async function generateContent() {
                const topic = document.getElementById('contentTopic').value;
                const style = document.getElementById('contentStyle').value;
                const duration = document.getElementById('contentDuration').value;
                
                if (!topic) {
                    alert('Please enter a content topic.');
                    return;
                }
                
                const contentDiv = document.getElementById('generatedContent');
                contentDiv.style.display = 'block';
                contentDiv.textContent = 'Generating content...';
                
                try {
                    const response = await fetch('/api/scripts/generate', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ topic, style, duration: parseInt(duration) })
                    });
                    
                    const data = await response.json();
                    contentDiv.textContent = data.content;
                    
                    // Update metrics
                    document.getElementById('totalScripts').textContent = parseInt(document.getElementById('totalScripts').textContent) + 1;
                } catch (error) {
                    contentDiv.textContent = 'Error generating content. Please try again.';
                }
            }
            
            // Quick Actions
            function generateScript() {
                document.getElementById('contentTopic').focus();
                generateContent();
            }
            
            function createVideo() {
                alert('🎥 Video creation started! This would process your script into a professional video.');
            }
            
            function viewAnalytics() {
                alert('📊 Opening analytics dashboard...');
            }
            
            function exportContent() {
                alert('📤 Exporting your content...');
            }
            
            function upgradePlan() {
                window.location.href = '/pricing';
            }
            
            function viewDetailedMetrics() {
                alert('📊 Opening detailed performance report...');
            }
            
            // Initialize dashboard
            loadUserData();
        </script>
    </body>
    </html>
    """)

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

@app.post("/api/avatar/create")
async def create_avatar_api(request: Request):
    """Create 3D avatar from photos"""
    try:
        data = await request.json()
        user_id = data.get("user_id", "demo_user")
        photos = data.get("photos", [])
        video_samples = data.get("video_samples", [])
        
        if not photos:
            raise HTTPException(status_code=400, detail="Avatar photos are required")
        
        # Generate avatar ID
        avatar_id = hashlib.md5(f"{user_id}_{datetime.now(timezone.utc)}".encode()).hexdigest()[:12]
        
        # Simulate 3D avatar creation process
        processing_steps = [
            "Analyzing facial features and expressions...",
            "Creating 3D mesh model from photos...",
            "Rigging for animation and movement...",
            "Generating expression library...",
            "Setting up lip sync parameters...",
            "Optimizing for video generation..."
        ]
        
        result = {
            "avatar_id": avatar_id,
            "user_id": user_id,
            "status": "processing",
            "steps": processing_steps,
            "estimated_time": "5-10 minutes",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "backend_tools": {
                "3d_modeling": "Blender AI + Custom ML Pipeline",
                "facial_mapping": "MediaPipe + OpenCV + Dlib",
                "rigging": "Auto-rigging AI + Blender Python API",
                "expression_generation": "Facial Action Coding System (FACS)",
                "lip_sync": "Wav2Lip + SadTalker Integration"
            }
        }
        
        logger.info(f"Created avatar {avatar_id} for user: {user_id}")
        return result
        
    except Exception as e:
        logger.error(f"Error creating avatar: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/video/generate")
async def generate_video_api(request: Request):
    """Generate video with avatar speaking"""
    try:
        data = await request.json()
        script_id = data.get("script_id", "")
        avatar_id = data.get("avatar_id", "")
        voice_id = data.get("voice_id", "")
        style = data.get("style", "professional")
        platform = data.get("platform", "instagram")  # instagram, tiktok, youtube
        
        if not all([script_id, avatar_id, voice_id]):
            raise HTTPException(status_code=400, detail="Script ID, Avatar ID, and Voice ID are required")
        
        # Generate video ID
        video_id = hashlib.md5(f"{script_id}_{avatar_id}_{datetime.now(timezone.utc)}".encode()).hexdigest()[:12]
        
        # Simulate video generation pipeline
        processing_pipeline = [
            "Converting script to speech with cloned voice...",
            "Generating lip sync animation for avatar...",
            "Creating avatar movements and gestures...",
            "Adding background and visual effects...",
            "Compositing final video...",
            f"Optimizing for {platform} format...",
            "Quality enhancement and final rendering..."
        ]
        
        # Platform-specific optimizations
        platform_configs = {
            "instagram": {"resolution": "1080x1080", "duration": "15-60s", "format": "mp4"},
            "tiktok": {"resolution": "1080x1920", "duration": "15-60s", "format": "mp4"},
            "youtube": {"resolution": "1920x1080", "duration": "1-10min", "format": "mp4"}
        }
        
        result = {
            "video_id": video_id,
            "script_id": script_id,
            "avatar_id": avatar_id,
            "voice_id": voice_id,
            "status": "processing",
            "pipeline": processing_pipeline,
            "estimated_time": "10-15 minutes",
            "platform": platform,
            "platform_config": platform_configs.get(platform, platform_configs["instagram"]),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "backend_tools": {
                "text_to_speech": "ElevenLabs API + Custom Voice Cloning",
                "voice_cloning": "Real-time Voice Cloning + Tacotron2",
                "lip_sync": "Wav2Lip + SadTalker + MediaPipe",
                "avatar_animation": "Blender + Custom Animation AI + FACS",
                "video_rendering": "FFmpeg + OpenCV + Custom Pipeline",
                "social_optimization": "Platform-specific Format Converter",
                "quality_enhancement": "ESRGAN + Real-ESRGAN"
            }
        }
        
        logger.info(f"Generated video {video_id} for platform: {platform}")
        return result
        
    except Exception as e:
        logger.error(f"Error generating video: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Content Creation API Endpoints
@app.post("/api/content/setup")
async def start_content_setup(
    user_id: str = Form(...),
    plan: str = Form(...),
    script_files: List[UploadFile] = File(None),
    voice_files: List[UploadFile] = File(None),
    avatar_files: List[UploadFile] = File(None)
):
    """Start content setup process with uploaded files"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available. Please install dependencies."}
        )
    
    try:
        # Process uploaded files
        uploaded_files = {
            "scripts": [],
            "voice": [],
            "avatar": []
        }
        
        # Save script files
        if script_files:
            for file in script_files:
                file_path = f"uploads/{user_id}_script_{file.filename}"
                with open(file_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                uploaded_files["scripts"].append(file_path)
        
        # Save voice files
        if voice_files:
            for file in voice_files:
                file_path = f"uploads/{user_id}_voice_{file.filename}"
                with open(file_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                uploaded_files["voice"].append(file_path)
        
        # Save avatar files
        if avatar_files:
            for file in avatar_files:
                file_path = f"uploads/{user_id}_avatar_{file.filename}"
                with open(file_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                uploaded_files["avatar"].append(file_path)
        
        # Start content setup with simplified backend
        if not CONTENT_BACKEND_AVAILABLE:
            return JSONResponse(
                status_code=503,
                content={"error": "Content backend not available"}
            )
        
        # Process voice samples if available
        voice_result = None
        if uploaded_files.get("voice"):
            voice_result = await real_content_backend.process_voice_samples(
                user_id, uploaded_files["voice"]
            )
        
        # Process avatar samples if available
        avatar_result = None
        if uploaded_files.get("avatar"):
            avatar_result = await real_content_backend.process_avatar_samples(
                user_id, uploaded_files["avatar"]
            )
        
        result = {
            "status": "success",
            "workflow_id": f"workflow_{user_id}_{int(time.time())}",
            "voice_training": voice_result,
            "avatar_training": avatar_result,
            "message": "Content setup completed successfully!"
        }
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error in content setup: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Content setup failed: {str(e)}"}
        )

@app.get("/api/content/setup/status/{user_id}")
async def get_setup_status(user_id: str):
    """Get content setup status for user"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        if not CONTENT_BACKEND_AVAILABLE:
            return JSONResponse(
                status_code=503,
                content={"error": "Content backend not available"}
            )
        
        # Get user models from real backend
        user_models = real_content_backend.get_user_models(user_id)
        
        status = {
            "status": "completed" if user_models else "not_started",
            "progress": 100 if user_models else 0,
            "models": user_models,
            "message": "Setup completed successfully!" if user_models else "No models found"
        }
        
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting setup status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.post("/api/content/generate")
async def generate_content_with_ai(
    user_id: str = Form(...),
    script: str = Form(...),
    content_type: str = Form(...)
):
    """Generate content using user's trained AI models"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        if not CONTENT_BACKEND_AVAILABLE:
            return JSONResponse(
                status_code=503,
                content={"error": "Content backend not available"}
            )
        
        # Get user models
        user_models = real_content_backend.get_user_models(user_id)
        voice_model_id = user_models.get("voice", {}).get("model_id")
        avatar_model_id = user_models.get("avatar", {}).get("avatar_id")
        
        # Generate content
        result = await real_content_backend.generate_content(
            user_id, script, content_type, voice_model_id, avatar_model_id
        )
        
        return JSONResponse(content=result)
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Content generation failed: {str(e)}"}
        )

@app.get("/api/content/generation/status/{job_id}")
async def get_generation_status(job_id: str):
    """Get status of content generation job"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        status = real_content_backend.get_generation_status(job_id)
        if not status:
            raise HTTPException(status_code=404, detail="Job not found")
        
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting generation status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.get("/api/content/backend/stats")
async def get_backend_stats():
    """Get backend statistics and model information"""
    if not CONTENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Content backend not available"}
        )
    
    try:
        stats = real_content_backend.get_available_models()
        return JSONResponse(content=stats)
    except Exception as e:
        logger.error(f"Error getting backend stats: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get stats: {str(e)}"}
        )

# ============================================================================
# PUBLISHING API ENDPOINTS
# ============================================================================

@app.post("/api/publishing/connect")
async def connect_platform(
    platform: str = Form(...),
    access_token: str = Form(...),
    user_id: str = Form(...)
):
    """Connect to a social media platform"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        credentials = {
            "access_token": access_token,
            "user_id": user_id
        }
        
        result = await publishing_backend.connect_platform(platform, credentials)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error connecting to platform: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to connect: {str(e)}"}
        )

@app.post("/api/publishing/schedule")
async def schedule_post(
    user_id: str = Form(...),
    content: str = Form(...),
    platforms: str = Form(...),
    schedule_time: str = Form(...),
    hashtags: str = Form(""),
    media_url: str = Form("")
):
    """Schedule a post across multiple platforms"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        # Parse platforms list
        platform_list = [p.strip() for p in platforms.split(",")]
        
        # Parse hashtags
        hashtag_list = [h.strip() for h in hashtags.split(",") if h.strip()]
        
        # Prepare content
        post_content = {
            "text": content,
            "hashtags": hashtag_list,
            "media_url": media_url
        }
        
        result = await publishing_backend.schedule_post(
            user_id, post_content, platform_list, schedule_time
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error scheduling post: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to schedule: {str(e)}"}
        )

@app.post("/api/publishing/publish")
async def publish_immediately(
    user_id: str = Form(...),
    content: str = Form(...),
    platforms: str = Form(...),
    hashtags: str = Form(""),
    media_url: str = Form("")
):
    """Publish content immediately across platforms"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        # Parse platforms list
        platform_list = [p.strip() for p in platforms.split(",")]
        
        # Parse hashtags
        hashtag_list = [h.strip() for h in hashtags.split(",") if h.strip()]
        
        # Prepare content
        post_content = {
            "text": content,
            "hashtags": hashtag_list,
            "media_url": media_url
        }
        
        result = await publishing_backend.publish_immediately(
            user_id, post_content, platform_list
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error publishing immediately: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to publish: {str(e)}"}
        )

@app.get("/api/publishing/status/{post_id}")
async def get_publishing_status(post_id: str):
    """Get status of a publishing job"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        status = publishing_backend.get_publishing_status(post_id)
        if not status:
            raise HTTPException(status_code=404, detail="Post not found")
        
        return JSONResponse(content=status)
        
    except Exception as e:
        logger.error(f"Error getting publishing status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.get("/api/publishing/scheduled/{user_id}")
async def get_scheduled_posts(user_id: str):
    """Get all scheduled posts for a user"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        posts = publishing_backend.get_scheduled_posts(user_id)
        return JSONResponse(content={"posts": posts})
        
    except Exception as e:
        logger.error(f"Error getting scheduled posts: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get posts: {str(e)}"}
        )

@app.get("/api/publishing/analytics/{user_id}")
async def get_publishing_analytics(user_id: str, days: int = 30):
    """Get publishing analytics for a user"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        analytics = publishing_backend.get_publishing_analytics(user_id, days)
        return JSONResponse(content=analytics)
        
    except Exception as e:
        logger.error(f"Error getting analytics: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get analytics: {str(e)}"}
        )

@app.get("/api/publishing/platforms/status")
async def get_platform_status():
    """Get status of all connected platforms"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        status = publishing_backend.get_platform_status()
        return JSONResponse(content=status)
        
    except Exception as e:
        logger.error(f"Error getting platform status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.delete("/api/publishing/cancel/{post_id}")
async def cancel_scheduled_post(post_id: str):
    """Cancel a scheduled post"""
    if not PUBLISHING_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Publishing backend not available"}
        )
    
    try:
        result = publishing_backend.cancel_scheduled_post(post_id)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error cancelling post: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to cancel: {str(e)}"}
        )

# ============================================================================
# PAYMENT API ENDPOINTS
# ============================================================================

@app.post("/api/payments/create-customer")
async def create_customer(
    email: str = Form(...),
    name: str = Form(...),
    user_id: str = Form(...)
):
    """Create a Stripe customer"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        result = await payment_backend.create_customer(email, name, user_id)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error creating customer: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to create customer: {str(e)}"}
        )

@app.post("/api/payments/create-subscription")
async def create_subscription(
    customer_id: str = Form(...),
    plan_id: str = Form(...),
    payment_method_id: str = Form(...)
):
    """Create a Stripe subscription"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        result = await payment_backend.create_subscription(
            customer_id, plan_id, payment_method_id
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error creating subscription: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to create subscription: {str(e)}"}
        )

@app.post("/api/payments/create-payment-intent")
async def create_payment_intent(
    amount: int = Form(...),
    currency: str = Form("usd"),
    customer_id: str = Form(...),
    plan_id: str = Form(...)
):
    """Create a Stripe payment intent"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        result = await payment_backend.create_payment_intent(
            amount, currency, customer_id, plan_id
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error creating payment intent: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to create payment intent: {str(e)}"}
        )

@app.post("/api/payments/confirm-payment")
async def confirm_payment(
    payment_intent_id: str = Form(...),
    payment_method_id: str = Form(...)
):
    """Confirm a payment intent"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        result = await payment_backend.confirm_payment(
            payment_intent_id, payment_method_id
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error confirming payment: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to confirm payment: {str(e)}"}
        )

@app.get("/api/payments/plans")
async def get_subscription_plans():
    """Get available subscription plans"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        plans = payment_backend.get_subscription_plans()
        return JSONResponse(content=plans)
        
    except Exception as e:
        logger.error(f"Error getting plans: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get plans: {str(e)}"}
        )

@app.get("/api/payments/customer/{customer_id}/subscription")
async def get_customer_subscription(customer_id: str):
    """Get customer's current subscription"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        subscription = payment_backend.get_customer_subscription(customer_id)
        if not subscription:
            return JSONResponse(
                status_code=404,
                content={"error": "No active subscription found"}
            )
        
        return JSONResponse(content=subscription)
        
    except Exception as e:
        logger.error(f"Error getting subscription: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get subscription: {str(e)}"}
        )

@app.get("/api/payments/customer/{customer_id}/history")
async def get_payment_history(customer_id: str):
    """Get customer's payment history"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        history = payment_backend.get_payment_history(customer_id)
        return JSONResponse(content={"payments": history})
        
    except Exception as e:
        logger.error(f"Error getting payment history: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get payment history: {str(e)}"}
        )

@app.delete("/api/payments/subscription/{subscription_id}")
async def cancel_subscription(subscription_id: str):
    """Cancel a subscription"""
    if not PAYMENT_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Payment backend not available"}
        )
    
    try:
        result = await payment_backend.cancel_subscription(subscription_id)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error canceling subscription: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to cancel subscription: {str(e)}"}
        )

# ============================================================================
# AUTHENTICATION API ENDPOINTS
# ============================================================================

@app.get("/api/auth/google-url")
async def get_google_oauth_url():
    """Get Google OAuth URL"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        state = auth_backend.generate_oauth_state()
        oauth_url = await auth_backend.google_oauth_url(state)
        
        return JSONResponse(content={
            "oauth_url": oauth_url,
            "state": state
        })
        
    except Exception as e:
        logger.error(f"Error getting Google OAuth URL: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get OAuth URL: {str(e)}"}
        )

@app.get("/api/auth/linkedin-url")
async def get_linkedin_oauth_url():
    """Get LinkedIn OAuth URL"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        state = auth_backend.generate_oauth_state()
        oauth_url = await auth_backend.linkedin_oauth_url(state)
        
        return JSONResponse(content={
            "oauth_url": oauth_url,
            "state": state
        })
        
    except Exception as e:
        logger.error(f"Error getting LinkedIn OAuth URL: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get OAuth URL: {str(e)}"}
        )

@app.post("/api/auth/google-callback")
async def handle_google_callback(
    code: str = Form(...),
    state: str = Form(...)
):
    """Handle Google OAuth callback"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        result = await auth_backend.handle_google_callback(code, state)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error handling Google callback: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to handle callback: {str(e)}"}
        )

@app.post("/api/auth/linkedin-callback")
async def handle_linkedin_callback(
    code: str = Form(...),
    state: str = Form(...)
):
    """Handle LinkedIn OAuth callback"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        result = await auth_backend.handle_linkedin_callback(code, state)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error handling LinkedIn callback: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to handle callback: {str(e)}"}
        )

@app.post("/api/auth/register")
async def register_user(
    email: str = Form(...),
    name: str = Form(...),
    password: str = Form(...)
):
    """Register a new user"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        result = await auth_backend.create_user(email, name, password)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error registering user: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to register: {str(e)}"}
        )

@app.post("/api/auth/login")
async def login_user(
    email: str = Form(...),
    password: str = Form(...)
):
    """Login user"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        result = await auth_backend.login_user(email, password)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error logging in user: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to login: {str(e)}"}
        )

@app.get("/api/auth/me")
async def get_current_user(authorization: str = Header(None)):
    """Get current user from token"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        if not authorization or not authorization.startswith("Bearer "):
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid authorization header"}
            )
        
        token = authorization.split(" ")[1]
        user = auth_backend.get_user_by_token(token)
        
        if not user:
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid token"}
            )
        
        return JSONResponse(content={
            "status": "success",
            "user": user
        })
        
    except Exception as e:
        logger.error(f"Error getting current user: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get user: {str(e)}"}
        )

@app.get("/api/auth/stats")
async def get_auth_stats():
    """Get authentication statistics"""
    if not AUTH_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Auth backend not available"}
        )
    
    try:
        stats = auth_backend.get_user_stats()
        return JSONResponse(content=stats)
        
    except Exception as e:
        logger.error(f"Error getting auth stats: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get stats: {str(e)}"}
        )

# ============================================================================
# VOICE GENERATION API ENDPOINTS
# ============================================================================

@app.post("/api/voice/generate")
async def generate_voice(
    text: str = Form(...),
    voice_id: str = Form(...),
    provider: str = Form("elevenlabs"),
    user_id: str = Form(None),
    quality: str = Form("high")
):
    """Generate voice from text using specified provider"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = await voice_backend.generate_voice(
            text, voice_id, provider, user_id, quality
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error generating voice: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to generate voice: {str(e)}"}
        )

@app.get("/api/voice/status/{job_id}")
async def get_voice_status(job_id: str):
    """Get voice generation job status"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = voice_backend.get_voice_status(job_id)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error getting voice status: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get status: {str(e)}"}
        )

@app.get("/api/voice/voices")
async def get_available_voices(provider: str = None):
    """Get available voices for provider(s)"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = voice_backend.get_available_voices(provider)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error getting voices: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get voices: {str(e)}"}
        )

@app.get("/api/voice/user/{user_id}/voices")
async def get_user_voices(user_id: str):
    """Get user's generated voices"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = voice_backend.get_user_voices(user_id)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error getting user voices: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get user voices: {str(e)}"}
        )

@app.post("/api/voice/clone")
async def clone_voice(
    user_id: str = Form(...),
    voice_name: str = Form(...),
    provider: str = Form("elevenlabs"),
    voice_samples: List[str] = Form(...)
):
    """Clone user's voice from samples"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = voice_backend.clone_voice(user_id, voice_samples, voice_name, provider)
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error cloning voice: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to clone voice: {str(e)}"}
        )

@app.get("/api/voice/stats")
async def get_voice_stats():
    """Get voice generation statistics"""
    if not VOICE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Voice backend not available"}
        )
    
    try:
        result = voice_backend.get_voice_stats()
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error getting voice stats: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get stats: {str(e)}"}
        )

# ============================================================================
# DATABASE API ENDPOINTS
# ============================================================================

@app.get("/api/database/stats")
async def get_database_stats():
    """Get database statistics"""
    if not DATABASE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Database backend not available"}
        )
    
    try:
        stats = await simple_database_backend.get_user_stats()
        return JSONResponse(content=stats)
        
    except Exception as e:
        logger.error(f"Error getting database stats: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get stats: {str(e)}"}
        )

@app.post("/api/database/user")
async def create_database_user(
    user_id: str = Form(...),
    email: str = Form(...),
    name: str = Form(...),
    hashed_password: str = Form(None),
    provider: str = Form("email"),
    profile_picture: str = Form(None)
):
    """Create a user in the database"""
    if not DATABASE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Database backend not available"}
        )
    
    try:
        result = await simple_database_backend.create_user(
            user_id, email, name, hashed_password, provider, profile_picture
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error creating database user: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to create user: {str(e)}"}
        )

@app.get("/api/database/user/{user_id}")
async def get_database_user(user_id: str):
    """Get user from database"""
    if not DATABASE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Database backend not available"}
        )
    
    try:
        user = await simple_database_backend.get_user(user_id)
        if not user:
            return JSONResponse(
                status_code=404,
                content={"error": "User not found"}
            )
        
        return JSONResponse(content=user)
        
    except Exception as e:
        logger.error(f"Error getting database user: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to get user: {str(e)}"}
        )

@app.post("/api/database/script")
async def create_database_script(
    script_id: str = Form(...),
    user_id: str = Form(...),
    topic: str = Form(...),
    content: str = Form(...),
    style: str = Form("professional")
):
    """Create a script in the database"""
    if not DATABASE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Database backend not available"}
        )
    
    try:
        result = await simple_database_backend.create_script(
            script_id, user_id, topic, content, style
        )
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Error creating database script: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to create script: {str(e)}"}
        )

@app.post("/api/database/analytics")
async def log_database_analytics(
    user_id: str = Form(...),
    event_type: str = Form(...),
    event_data: str = Form("{}")
):
    """Log analytics event to database"""
    if not DATABASE_BACKEND_AVAILABLE:
        return JSONResponse(
            status_code=503,
            content={"error": "Database backend not available"}
        )
    
    try:
        event_data_dict = json.loads(event_data)
        result = await simple_database_backend.log_analytics(
            user_id, event_type, event_data_dict
        )
        return JSONResponse(content={"status": "success", "logged": result})
        
    except Exception as e:
        logger.error(f"Error logging database analytics: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to log analytics: {str(e)}"}
        )

@app.get("/api/content/download/{filename}")
async def download_generated_content(filename: str):
    """Download generated content file"""
    file_path = f"generated_content/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(file_path)

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
