FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create directory for trained models
RUN mkdir -p trained_models

EXPOSE 5002

CMD ["python", "app.py"]
