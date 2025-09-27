-- Content X AI Studio - Database Initialization

-- Create users table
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
);

-- Create scripts table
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
);

-- Create videos table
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
);

-- Create voice_jobs table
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
);

-- Create content_jobs table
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
);

-- Create analytics table
CREATE TABLE IF NOT EXISTS analytics (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(16) REFERENCES users(user_id),
    event_type VARCHAR(50) NOT NULL,
    event_data JSONB DEFAULT '{}',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_scripts_user_id ON scripts(user_id);
CREATE INDEX IF NOT EXISTS idx_videos_user_id ON videos(user_id);
CREATE INDEX IF NOT EXISTS idx_voice_jobs_user_id ON voice_jobs(user_id);
CREATE INDEX IF NOT EXISTS idx_content_jobs_user_id ON content_jobs(user_id);
CREATE INDEX IF NOT EXISTS idx_analytics_user_id ON analytics(user_id);
CREATE INDEX IF NOT EXISTS idx_analytics_timestamp ON analytics(timestamp);
