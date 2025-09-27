# Content X AI Studio - Production Dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    ffmpeg \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY simple_requirements.txt .
RUN pip install --no-cache-dir -r simple_requirements.txt

# Install additional dependencies for content generation
RUN pip install --no-cache-dir \
    opencv-python \
    ffmpeg-python \
    moviepy \
    asyncpg

# Copy application files
COPY simple_main.py .
COPY real_content_backend.py .
COPY publishing_backend.py .
COPY payment_backend.py .
COPY auth_backend.py .
COPY voice_backend.py .
COPY simple_database_backend.py .

# Create directories for generated content
RUN mkdir -p generated_content uploads

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Start the application
CMD ["python", "simple_main.py"]
