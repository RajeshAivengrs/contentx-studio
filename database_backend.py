"""
Content X AI Studio - Database Backend
PostgreSQL integration for production data persistence
"""

import asyncio
import json
import logging
import os
import time
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
import asyncpg
import hashlib

logger = logging.getLogger(__name__)

class DatabaseBackend:
    def __init__(self):
        # Database configuration
        self.database_url = os.getenv("DATABASE_URL", "postgresql://ai_user:ai_password@localhost:5432/ai_content_studio")
        self.redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        
        # Connection pool
        self.pool = None
        self.connected = False
        
        # Initialize connection (will be called when needed)
        self._initialized = False
    
    async def ensure_initialized(self):
        """Ensure database is initialized"""
        if not self._initialized:
            await self.initialize_database()
            self._initialized = True
    
    async def initialize_database(self):
        """Initialize database connection pool"""
        try:
            self.pool = await asyncpg.create_pool(
                self.database_url,
                min_size=1,
                max_size=10,
                command_timeout=60
            )
            self.connected = True
            logger.info("Database connection pool initialized successfully")
            
            # Create tables if they don't exist
            await self.create_tables()
            
        except Exception as e:
            logger.error(f"Failed to initialize database: {e}")
            self.connected = False
    
    async def create_tables(self):
        """Create database tables if they don't exist"""
        try:
            async with self.pool.acquire() as conn:
                # Create users table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        user_id VARCHAR(16) PRIMARY KEY,
                        email VARCHAR(255) UNIQUE NOT NULL,
                        name VARCHAR(255) NOT NULL,
                        hashed_password VARCHAR(255),
                        provider VARCHAR(50) DEFAULT 'email',
                        subscription_plan VARCHAR(50) DEFAULT 'inactive',
                        profile_picture TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        last_login TIMESTAMP,
                        profile_data JSONB DEFAULT '{}',
                        preferences JSONB DEFAULT '{}',
                        usage_stats JSONB DEFAULT '{}'
                    )
                """)
                
                # Create scripts table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS scripts (
                        script_id VARCHAR(36) PRIMARY KEY,
                        user_id VARCHAR(16) REFERENCES users(user_id),
                        topic VARCHAR(255) NOT NULL,
                        content TEXT NOT NULL,
                        style VARCHAR(50) DEFAULT 'professional',
                        duration INTEGER DEFAULT 30,
                        word_count INTEGER,
                        estimated_duration INTEGER,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        provider VARCHAR(50) DEFAULT 'ensemble_ai',
                        cost DECIMAL(10,4) DEFAULT 0.0,
                        quality_score DECIMAL(3,2) DEFAULT 0.0
                    )
                """)
                
                # Create videos table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS videos (
                        video_id VARCHAR(36) PRIMARY KEY,
                        script_id VARCHAR(36) REFERENCES scripts(script_id),
                        user_id VARCHAR(16) REFERENCES users(user_id),
                        style VARCHAR(50) DEFAULT 'professional',
                        voice_id VARCHAR(50),
                        video_url TEXT,
                        thumbnail_url TEXT,
                        duration INTEGER,
                        resolution VARCHAR(20) DEFAULT '1920x1080',
                        format VARCHAR(10) DEFAULT 'mp4',
                        file_size BIGINT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        status VARCHAR(20) DEFAULT 'completed',
                        cost DECIMAL(10,4) DEFAULT 0.0,
                        quality_score DECIMAL(3,2) DEFAULT 0.0
                    )
                """)
                
                # Create voice_jobs table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS voice_jobs (
                        job_id VARCHAR(36) PRIMARY KEY,
                        user_id VARCHAR(16) REFERENCES users(user_id),
                        text TEXT NOT NULL,
                        voice_id VARCHAR(50) NOT NULL,
                        provider VARCHAR(50) NOT NULL,
                        quality VARCHAR(20) DEFAULT 'high',
                        status VARCHAR(20) DEFAULT 'processing',
                        audio_url TEXT,
                        duration INTEGER,
                        file_size BIGINT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        completed_at TIMESTAMP,
                        error_message TEXT
                    )
                """)
                
                # Create content_jobs table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS content_jobs (
                        job_id VARCHAR(36) PRIMARY KEY,
                        user_id VARCHAR(16) REFERENCES users(user_id),
                        content_type VARCHAR(50) NOT NULL,
                        script TEXT,
                        status VARCHAR(20) DEFAULT 'processing',
                        progress INTEGER DEFAULT 0,
                        result_url TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        completed_at TIMESTAMP,
                        error_message TEXT
                    )
                """)
                
                # Create analytics table
                await conn.execute("""
                    CREATE TABLE IF NOT EXISTS analytics (
                        id SERIAL PRIMARY KEY,
                        user_id VARCHAR(16) REFERENCES users(user_id),
                        event_type VARCHAR(50) NOT NULL,
                        event_data JSONB DEFAULT '{}',
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Create indexes
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)")
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_scripts_user_id ON scripts(user_id)")
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_videos_user_id ON videos(user_id)")
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_voice_jobs_user_id ON voice_jobs(user_id)")
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_content_jobs_user_id ON content_jobs(user_id)")
                await conn.execute("CREATE INDEX IF NOT EXISTS idx_analytics_user_id ON analytics(user_id)")
                
                logger.info("Database tables created successfully")
                
        except Exception as e:
            logger.error(f"Failed to create tables: {e}")
    
    async def create_user(self, user_id: str, email: str, name: str, 
                         hashed_password: str = None, provider: str = "email",
                         profile_picture: str = None) -> Dict[str, Any]:
        """Create a new user in the database"""
        try:
            await self.ensure_initialized()
            if not self.connected:
                return {"status": "error", "error": "Database not connected"}
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    INSERT INTO users (user_id, email, name, hashed_password, provider, profile_picture)
                    VALUES ($1, $2, $3, $4, $5, $6)
                    ON CONFLICT (user_id) DO UPDATE SET
                        email = EXCLUDED.email,
                        name = EXCLUDED.name,
                        last_login = CURRENT_TIMESTAMP
                """, user_id, email, name, hashed_password, provider, profile_picture)
                
                logger.info(f"User created/updated in database: {user_id}")
                
                return {
                    "status": "success",
                    "user_id": user_id,
                    "email": email,
                    "name": name,
                    "provider": provider
                }
                
        except Exception as e:
            logger.error(f"Error creating user: {e}")
            return {"status": "error", "error": str(e)}
    
    async def get_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user from database"""
        try:
            if not self.connected:
                return None
            
            async with self.pool.acquire() as conn:
                row = await conn.fetchrow("""
                    SELECT user_id, email, name, provider, subscription_plan, 
                           profile_picture, created_at, last_login, profile_data, 
                           preferences, usage_stats
                    FROM users WHERE user_id = $1
                """, user_id)
                
                if row:
                    return dict(row)
                return None
                
        except Exception as e:
            logger.error(f"Error getting user: {e}")
            return None
    
    async def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user by email from database"""
        try:
            if not self.connected:
                return None
            
            async with self.pool.acquire() as conn:
                row = await conn.fetchrow("""
                    SELECT user_id, email, name, provider, subscription_plan, 
                           profile_picture, created_at, last_login, profile_data, 
                           preferences, usage_stats
                    FROM users WHERE email = $1
                """, email)
                
                if row:
                    return dict(row)
                return None
                
        except Exception as e:
            logger.error(f"Error getting user by email: {e}")
            return None
    
    async def update_user_login(self, user_id: str) -> bool:
        """Update user's last login timestamp"""
        try:
            if not self.connected:
                return False
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    UPDATE users SET last_login = CURRENT_TIMESTAMP 
                    WHERE user_id = $1
                """, user_id)
                
                return True
                
        except Exception as e:
            logger.error(f"Error updating user login: {e}")
            return False
    
    async def create_script(self, script_id: str, user_id: str, topic: str, 
                           content: str, style: str = "professional") -> Dict[str, Any]:
        """Create a new script in the database"""
        try:
            if not self.connected:
                return {"status": "error", "error": "Database not connected"}
            
            word_count = len(content.split())
            estimated_duration = word_count * 0.5  # Rough estimate: 0.5 seconds per word
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    INSERT INTO scripts (script_id, user_id, topic, content, style, 
                                       word_count, estimated_duration)
                    VALUES ($1, $2, $3, $4, $5, $6, $7)
                """, script_id, user_id, topic, content, style, word_count, estimated_duration)
                
                logger.info(f"Script created in database: {script_id}")
                
                return {
                    "status": "success",
                    "script_id": script_id,
                    "user_id": user_id,
                    "word_count": word_count,
                    "estimated_duration": estimated_duration
                }
                
        except Exception as e:
            logger.error(f"Error creating script: {e}")
            return {"status": "error", "error": str(e)}
    
    async def create_voice_job(self, job_id: str, user_id: str, text: str, 
                              voice_id: str, provider: str, quality: str = "high") -> Dict[str, Any]:
        """Create a voice generation job in the database"""
        try:
            if not self.connected:
                return {"status": "error", "error": "Database not connected"}
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    INSERT INTO voice_jobs (job_id, user_id, text, voice_id, provider, quality)
                    VALUES ($1, $2, $3, $4, $5, $6)
                """, job_id, user_id, text, voice_id, provider, quality)
                
                logger.info(f"Voice job created in database: {job_id}")
                
                return {
                    "status": "success",
                    "job_id": job_id,
                    "user_id": user_id
                }
                
        except Exception as e:
            logger.error(f"Error creating voice job: {e}")
            return {"status": "error", "error": str(e)}
    
    async def update_voice_job(self, job_id: str, status: str, audio_url: str = None,
                              duration: int = None, file_size: int = None, 
                              error_message: str = None) -> bool:
        """Update voice job status in the database"""
        try:
            if not self.connected:
                return False
            
            async with self.pool.acquire() as conn:
                if status == "completed":
                    await conn.execute("""
                        UPDATE voice_jobs 
                        SET status = $1, audio_url = $2, duration = $3, 
                            file_size = $4, completed_at = CURRENT_TIMESTAMP
                        WHERE job_id = $5
                    """, status, audio_url, duration, file_size, job_id)
                elif status == "failed":
                    await conn.execute("""
                        UPDATE voice_jobs 
                        SET status = $1, error_message = $2, completed_at = CURRENT_TIMESTAMP
                        WHERE job_id = $3
                    """, status, error_message, job_id)
                else:
                    await conn.execute("""
                        UPDATE voice_jobs SET status = $1 WHERE job_id = $2
                    """, status, job_id)
                
                return True
                
        except Exception as e:
            logger.error(f"Error updating voice job: {e}")
            return False
    
    async def get_voice_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get voice job from database"""
        try:
            if not self.connected:
                return None
            
            async with self.pool.acquire() as conn:
                row = await conn.fetchrow("""
                    SELECT job_id, user_id, text, voice_id, provider, quality,
                           status, audio_url, duration, file_size, created_at, 
                           completed_at, error_message
                    FROM voice_jobs WHERE job_id = $1
                """, job_id)
                
                if row:
                    return dict(row)
                return None
                
        except Exception as e:
            logger.error(f"Error getting voice job: {e}")
            return None
    
    async def create_content_job(self, job_id: str, user_id: str, content_type: str, 
                                script: str = None) -> Dict[str, Any]:
        """Create a content generation job in the database"""
        try:
            if not self.connected:
                return {"status": "error", "error": "Database not connected"}
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    INSERT INTO content_jobs (job_id, user_id, content_type, script)
                    VALUES ($1, $2, $3, $4)
                """, job_id, user_id, content_type, script)
                
                logger.info(f"Content job created in database: {job_id}")
                
                return {
                    "status": "success",
                    "job_id": job_id,
                    "user_id": user_id
                }
                
        except Exception as e:
            logger.error(f"Error creating content job: {e}")
            return {"status": "error", "error": str(e)}
    
    async def update_content_job(self, job_id: str, status: str, progress: int = None,
                                result_url: str = None, error_message: str = None) -> bool:
        """Update content job status in the database"""
        try:
            if not self.connected:
                return False
            
            async with self.pool.acquire() as conn:
                if status == "completed":
                    await conn.execute("""
                        UPDATE content_jobs 
                        SET status = $1, progress = $2, result_url = $3, 
                            completed_at = CURRENT_TIMESTAMP
                        WHERE job_id = $4
                    """, status, progress, result_url, job_id)
                elif status == "failed":
                    await conn.execute("""
                        UPDATE content_jobs 
                        SET status = $1, error_message = $2, completed_at = CURRENT_TIMESTAMP
                        WHERE job_id = $3
                    """, status, error_message, job_id)
                else:
                    await conn.execute("""
                        UPDATE content_jobs 
                        SET status = $1, progress = $2 WHERE job_id = $3
                    """, status, progress, job_id)
                
                return True
                
        except Exception as e:
            logger.error(f"Error updating content job: {e}")
            return False
    
    async def get_content_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get content job from database"""
        try:
            if not self.connected:
                return None
            
            async with self.pool.acquire() as conn:
                row = await conn.fetchrow("""
                    SELECT job_id, user_id, content_type, script, status, progress,
                           result_url, created_at, completed_at, error_message
                    FROM content_jobs WHERE job_id = $1
                """, job_id)
                
                if row:
                    return dict(row)
                return None
                
        except Exception as e:
            logger.error(f"Error getting content job: {e}")
            return None
    
    async def log_analytics(self, user_id: str, event_type: str, event_data: Dict[str, Any]) -> bool:
        """Log analytics event to database"""
        try:
            if not self.connected:
                return False
            
            async with self.pool.acquire() as conn:
                await conn.execute("""
                    INSERT INTO analytics (user_id, event_type, event_data)
                    VALUES ($1, $2, $3)
                """, user_id, event_type, json.dumps(event_data))
                
                return True
                
        except Exception as e:
            logger.error(f"Error logging analytics: {e}")
            return False
    
    async def get_user_stats(self) -> Dict[str, Any]:
        """Get user statistics from database"""
        try:
            if not self.connected:
                return {"error": "Database not connected"}
            
            async with self.pool.acquire() as conn:
                # Get total users
                total_users = await conn.fetchval("SELECT COUNT(*) FROM users")
                
                # Get active users (logged in last 30 days)
                active_users = await conn.fetchval("""
                    SELECT COUNT(*) FROM users 
                    WHERE last_login > CURRENT_TIMESTAMP - INTERVAL '30 days'
                """)
                
                # Get new users (created last 30 days)
                new_users = await conn.fetchval("""
                    SELECT COUNT(*) FROM users 
                    WHERE created_at > CURRENT_TIMESTAMP - INTERVAL '30 days'
                """)
                
                # Get total scripts
                total_scripts = await conn.fetchval("SELECT COUNT(*) FROM scripts")
                
                # Get total voice jobs
                total_voice_jobs = await conn.fetchval("SELECT COUNT(*) FROM voice_jobs")
                
                # Get completed voice jobs
                completed_voice_jobs = await conn.fetchval("""
                    SELECT COUNT(*) FROM voice_jobs WHERE status = 'completed'
                """)
                
                return {
                    "total_users": total_users,
                    "active_users": active_users,
                    "new_users": new_users,
                    "total_scripts": total_scripts,
                    "total_voice_jobs": total_voice_jobs,
                    "completed_voice_jobs": completed_voice_jobs,
                    "success_rate": (completed_voice_jobs / total_voice_jobs * 100) if total_voice_jobs > 0 else 0
                }
                
        except Exception as e:
            logger.error(f"Error getting user stats: {e}")
            return {"error": str(e)}
    
    async def close(self):
        """Close database connection pool"""
        if self.pool:
            await self.pool.close()
            self.connected = False
            logger.info("Database connection pool closed")

# Initialize database backend
database_backend = DatabaseBackend()
