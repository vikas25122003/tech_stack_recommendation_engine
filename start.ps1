# Tech Stack Recommendation System - Quick Start Script
# PowerShell script for Windows

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Tech Stack Recommendation System" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is installed
Write-Host "Checking Docker installation..." -ForegroundColor Yellow
try {
    docker --version | Out-Null
    docker-compose --version | Out-Null
    Write-Host "✓ Docker is installed" -ForegroundColor Green
    $dockerInstalled = $true
} catch {
    Write-Host "✗ Docker is not installed" -ForegroundColor Red
    $dockerInstalled = $false
}

Write-Host ""
Write-Host "Choose an option:" -ForegroundColor Cyan
Write-Host "1. Start with Docker (Recommended)" -ForegroundColor White
Write-Host "2. Start services locally" -ForegroundColor White
Write-Host "3. Build Docker images only" -ForegroundColor White
Write-Host "4. Stop all services" -ForegroundColor White
Write-Host "5. View logs" -ForegroundColor White
Write-Host "6. Train ML models" -ForegroundColor White
Write-Host "7. Exit" -ForegroundColor White
Write-Host ""

$choice = Read-Host "Enter your choice (1-7)"

switch ($choice) {
    "1" {
        if ($dockerInstalled) {
            Write-Host ""
            Write-Host "Building and starting all services with Docker..." -ForegroundColor Yellow
            docker-compose up --build
        } else {
            Write-Host "Docker is not installed. Please install Docker first." -ForegroundColor Red
        }
    }
    "2" {
        Write-Host ""
        Write-Host "Starting services locally..." -ForegroundColor Yellow
        Write-Host "This will open 4 separate windows for each service" -ForegroundColor Cyan
        Write-Host ""
        
        # Start Prolog Service
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\services\prolog-service'; Write-Host 'Starting Prolog Service...' -ForegroundColor Green; pip install -r requirements.txt; python app.py"
        
        # Start ML Service
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\services\ml-service'; Write-Host 'Starting ML Service...' -ForegroundColor Green; pip install -r requirements.txt; python app.py"
        
        # Start RL Service
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\services\rl-service'; Write-Host 'Starting RL Service...' -ForegroundColor Green; pip install -r requirements.txt; python app.py"
        
        # Wait a bit before starting orchestrator
        Start-Sleep -Seconds 3
        
        # Start Orchestrator
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\services\orchestrator'; Write-Host 'Starting Orchestrator...' -ForegroundColor Green; pip install -r requirements.txt; python app.py"
        
        Write-Host "All services are starting..." -ForegroundColor Green
        Write-Host "Access the application at: http://localhost:5000" -ForegroundColor Cyan
    }
    "3" {
        if ($dockerInstalled) {
            Write-Host ""
            Write-Host "Building Docker images..." -ForegroundColor Yellow
            docker-compose build
            Write-Host "✓ Build complete!" -ForegroundColor Green
        } else {
            Write-Host "Docker is not installed. Please install Docker first." -ForegroundColor Red
        }
    }
    "4" {
        if ($dockerInstalled) {
            Write-Host ""
            Write-Host "Stopping all services..." -ForegroundColor Yellow
            docker-compose down
            Write-Host "✓ All services stopped" -ForegroundColor Green
        } else {
            Write-Host "Docker is not installed. Please stop services manually." -ForegroundColor Red
        }
    }
    "5" {
        if ($dockerInstalled) {
            Write-Host ""
            Write-Host "Viewing logs (Press Ctrl+C to exit)..." -ForegroundColor Yellow
            docker-compose logs -f
        } else {
            Write-Host "Docker is not installed." -ForegroundColor Red
        }
    }
    "6" {
        Write-Host ""
        Write-Host "Training ML models..." -ForegroundColor Yellow
        try {
            $response = Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post -ContentType "application/json"
            Write-Host "✓ ML Training complete!" -ForegroundColor Green
            Write-Host ($response | ConvertTo-Json)
        } catch {
            Write-Host "✗ Error: Make sure ML service is running on port 5002" -ForegroundColor Red
        }
        
        Write-Host ""
        Write-Host "Training RL agent..." -ForegroundColor Yellow
        try {
            $body = @{ episodes = 100 } | ConvertTo-Json
            $response = Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body $body -ContentType "application/json"
            Write-Host "✓ RL Training complete!" -ForegroundColor Green
            Write-Host ($response | ConvertTo-Json)
        } catch {
            Write-Host "✗ Error: Make sure RL service is running on port 5003" -ForegroundColor Red
        }
    }
    "7" {
        Write-Host "Goodbye!" -ForegroundColor Cyan
        exit
    }
    default {
        Write-Host "Invalid choice" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
