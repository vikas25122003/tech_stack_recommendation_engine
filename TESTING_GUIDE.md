# Testing Guide - Tech Stack Recommendation System

## 🧪 Complete Testing Guide

This guide helps you test all components of the system.

---

## 1️⃣ Quick Start Test

### Step 1: Start the System

```powershell
# Using PowerShell script (Windows)
.\start.ps1

# Or using Docker
docker-compose up --build
```

### Step 2: Open Web Browser

Navigate to: **http://localhost:5000**

### Step 3: Fill the Form

- **Project Type**: Web Application
- **Team Size**: 5
- **Timeline**: 6 months
- **Budget**: Medium
- **Scalability**: High
- **Security**: Medium

### Step 4: Click "Get Recommendation"

You should see a tech stack recommendation with confidence scores!

---

## 2️⃣ Testing Individual Services

### Prolog Service (Port 5001)

**Test 1: Get Recommendation**

```powershell
$body = @{
    project_type = "web_app"
    scalability_need = "high"
    team_size = 5
    budget = "medium"
    security_level = "medium"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5001/reason" -Method Post -Body $body -ContentType "application/json"
```

**Expected Output**:

```json
{
  "backend": "Django",
  "frontend": "React",
  "database": "PostgreSQL",
  "deployment": "Docker",
  "reasoning": "Rule-based recommendation...",
  "confidence": 0.95
}
```

**Test 2: Validate Stack**

```powershell
$body = @{
    backend = "django"
    frontend = "react"
    database = "postgresql"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5001/validate" -Method Post -Body $body -ContentType "application/json"
```

---

### ML Service (Port 5002)

**Test 1: Train Models**

```powershell
Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post -ContentType "application/json"
```

**Expected Output**:

```json
{
  "status": "training_complete",
  "results": {
    "classifier": {
      "backend_accuracy": 0.90,
      "frontend_accuracy": 0.85,
      ...
    }
  }
}
```

**Test 2: Classification**

```powershell
$body = @{
    features = @(5, 2, 6, 3, 2, 0)
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5002/classify" -Method Post -Body $body -ContentType "application/json"
```

**Test 3: Clustering**

```powershell
$body = @{
    features = @(5, 2, 6, 3, 2)
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5002/cluster" -Method Post -Body $body -ContentType "application/json"
```

**Test 4: Success Prediction**

```powershell
$body = @{
    features = @(5, 2, 6, 3, 2, 0)
    recommended_backend = "Django"
    recommended_frontend = "React"
    recommended_database = "PostgreSQL"
    recommended_deployment = "Docker"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5002/predict_success" -Method Post -Body $body -ContentType "application/json"
```

---

### RL Service (Port 5003)

**Test 1: Get Recommendation**

```powershell
$body = @{
    project_type = "web_app"
    team_size = 5
    budget = "medium"
    timeline = 6
    scalability_need = "high"
    security_level = "medium"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5003/recommend" -Method Post -Body $body -ContentType "application/json"
```

**Expected Output**:

```json
{
  "recommended_stack": {
    "backend": "Django",
    "frontend": "React",
    "database": "PostgreSQL",
    "deployment": "Docker"
  },
  "confidence": 0.75,
  "expected_reward": 0.85,
  ...
}
```

**Test 2: Train Agent**

```powershell
$body = @{
    episodes = 100
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body $body -ContentType "application/json"
```

**Test 3: Get Statistics**

```powershell
Invoke-RestMethod -Uri "http://localhost:5003/statistics" -Method Get
```

**Test 4: Submit Feedback**

```powershell
$body = @{
    project_requirements = @{
        project_type = "web_app"
        team_size = 5
        budget = "medium"
        timeline = 6
        scalability_need = "high"
        security_level = "medium"
    }
    action = 0
    user_rating = 5
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5003/feedback" -Method Post -Body $body -ContentType "application/json"
```

**Test 5: Get Tech Stacks**

```powershell
Invoke-RestMethod -Uri "http://localhost:5003/tech_stacks" -Method Get
```

---

### Orchestrator Service (Port 5000)

**Test 1: Health Check**

```powershell
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get
```

**Expected Output**:

```json
{
  "status": "healthy",
  "services": {
    "prolog": "healthy",
    "ml": "healthy",
    "rl": "healthy"
  }
}
```

**Test 2: Full Recommendation**

```powershell
$body = @{
    project_type = "web_app"
    team_size = 5
    budget = "medium"
    timeline = 6
    scalability_need = "high"
    security_level = "medium"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $body -ContentType "application/json"
```

**Test 3: Train ML Models**

```powershell
Invoke-RestMethod -Uri "http://localhost:5000/train_ml" -Method Post -ContentType "application/json"
```

**Test 4: Train RL Agent**

```powershell
$body = @{
    episodes = 100
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/train_rl" -Method Post -Body $body -ContentType "application/json"
```

---

## 3️⃣ End-to-End Testing Scenarios

### Scenario 1: Startup MVP

```json
{
  "project_type": "startup_mvp",
  "team_size": 2,
  "budget": "low",
  "timeline": 2,
  "scalability_need": "low",
  "security_level": "low"
}
```

**Expected**: Flask, Vue, SQLite, Heroku

### Scenario 2: Enterprise Application

```json
{
  "project_type": "enterprise_app",
  "team_size": 15,
  "budget": "high",
  "timeline": 12,
  "scalability_need": "high",
  "security_level": "high"
}
```

**Expected**: Spring Boot, Angular, PostgreSQL, Kubernetes

### Scenario 3: E-Commerce Platform

```json
{
  "project_type": "ecommerce",
  "team_size": 8,
  "budget": "high",
  "timeline": 9,
  "scalability_need": "high",
  "security_level": "high"
}
```

**Expected**: Django, React, PostgreSQL, AWS

### Scenario 4: Real-time Application

```json
{
  "project_type": "realtime_app",
  "team_size": 6,
  "budget": "medium",
  "timeline": 5,
  "scalability_need": "high",
  "security_level": "medium"
}
```

**Expected**: Node.js, Vue/React, Redis/MongoDB, Docker

### Scenario 5: API Service

```json
{
  "project_type": "api_service",
  "team_size": 4,
  "budget": "medium",
  "timeline": 4,
  "scalability_need": "medium",
  "security_level": "high"
}
```

**Expected**: FastAPI, None/React, MongoDB, Docker

---

## 4️⃣ Using cURL (Cross-platform)

### Health Check

```bash
curl http://localhost:5000/health
```

### Get Recommendation

```bash
curl -X POST http://localhost:5000/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "project_type": "web_app",
    "team_size": 5,
    "budget": "medium",
    "timeline": 6,
    "scalability_need": "high",
    "security_level": "medium"
  }'
```

### Train ML

```bash
curl -X POST http://localhost:5002/train \
  -H "Content-Type: application/json"
```

### Train RL

```bash
curl -X POST http://localhost:5003/train \
  -H "Content-Type: application/json" \
  -d '{"episodes": 100}'
```

---

## 5️⃣ Verification Checklist

### ✅ Before Testing

- [ ] All 4 services are running
- [ ] Data file exists: `data/sample_projects.csv`
- [ ] Ports are available: 5000, 5001, 5002, 5003
- [ ] No firewall blocking localhost

### ✅ Basic Tests

- [ ] Web interface loads at http://localhost:5000
- [ ] Form submission works
- [ ] Results page displays recommendations
- [ ] All 4 tech components are recommended
- [ ] Confidence score is displayed

### ✅ Advanced Tests

- [ ] ML models can be trained
- [ ] RL agent can be trained
- [ ] Feedback submission works
- [ ] Statistics are updated
- [ ] Health check shows all services healthy

### ✅ Integration Tests

- [ ] Prolog service provides reasoning
- [ ] ML service provides predictions
- [ ] RL service provides adaptive recommendation
- [ ] Orchestrator combines all results
- [ ] Alternatives are shown
- [ ] Success score is calculated

---

## 6️⃣ Performance Testing

### Response Time Test

```powershell
Measure-Command {
    $body = @{
        project_type = "web_app"
        team_size = 5
        budget = "medium"
        timeline = 6
        scalability_need = "high"
        security_level = "medium"
    } | ConvertTo-Json

    Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $body -ContentType "application/json"
}
```

**Target**: < 2 seconds

### Load Test (Multiple Requests)

```powershell
1..10 | ForEach-Object {
    Start-Job -ScriptBlock {
        $body = @{
            project_type = "web_app"
            team_size = 5
            budget = "medium"
            timeline = 6
            scalability_need = "high"
            security_level = "medium"
        } | ConvertTo-Json

        Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $body -ContentType "application/json"
    }
}

Get-Job | Wait-Job | Receive-Job
```

---

## 7️⃣ Troubleshooting Common Issues

### Issue: Service Not Responding

**Solution**:

```powershell
# Check if service is running
docker ps

# Check service logs
docker-compose logs [service-name]

# Restart service
docker-compose restart [service-name]
```

### Issue: "Connection Refused"

**Solution**:

- Wait 10-30 seconds for services to fully start
- Check if port is already in use
- Verify Docker containers are running

### Issue: "Model Not Trained"

**Solution**:

```powershell
# Train ML models
Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post

# Train RL agent
Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body '{"episodes":100}' -ContentType "application/json"
```

### Issue: Low Accuracy

**Solution**:

- Add more training data to `sample_projects.csv`
- Increase RL training episodes
- Adjust model parameters

---

## 8️⃣ Testing Feedback Loop

### Step 1: Get Recommendation

```powershell
$response = Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $body -ContentType "application/json"
```

### Step 2: Submit High Rating (5 stars)

```powershell
$feedback = @{
    project_requirements = $body | ConvertFrom-Json
    action = 0
    user_rating = 5
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5003/feedback" -Method Post -Body $feedback -ContentType "application/json"
```

### Step 3: Check Statistics

```powershell
Invoke-RestMethod -Uri "http://localhost:5003/statistics" -Method Get
```

### Step 4: Get New Recommendation

The agent should now be more confident!

---

## 9️⃣ Docker-Specific Tests

### View Container Logs

```bash
docker-compose logs -f orchestrator
docker-compose logs -f prolog-service
docker-compose logs -f ml-service
docker-compose logs -f rl-service
```

### Enter Container Shell

```bash
docker exec -it tech-stack-orchestrator /bin/bash
docker exec -it tech-stack-ml /bin/bash
```

### Check Container Resources

```bash
docker stats
```

---

## 🎯 Success Criteria

### System is Working if:

- ✅ All 4 services respond to health checks
- ✅ Web interface loads without errors
- ✅ Recommendations are returned within 2 seconds
- ✅ Confidence scores are > 0.5
- ✅ ML training completes successfully
- ✅ RL agent improves with feedback
- ✅ No errors in logs

---

## 📊 Expected Results Summary

| Test          | Expected Result | Acceptable Range |
| ------------- | --------------- | ---------------- |
| Response Time | < 2 seconds     | 0.5 - 3 seconds  |
| ML Accuracy   | 85-95%          | 75-95%           |
| RL Confidence | 0.7-0.9         | 0.5-1.0          |
| Success Score | 70-90           | 50-100           |
| Health Check  | All healthy     | At least 3/4     |

---

**Happy Testing! 🧪✨**
