FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install only Flask dependencies (skip PySwip due to compatibility issues)
# The service has robust fallback logic that doesn't require PySwip
RUN pip install --no-cache-dir Flask==2.3.0 flask-cors==4.0.0

# Copy application files
COPY . .

# Set environment variable to skip PySwip loading
ENV SKIP_PROLOG=true

EXPOSE 5001

# Use Python unbuffered mode for better logging
CMD ["python", "-u", "app.py"]
