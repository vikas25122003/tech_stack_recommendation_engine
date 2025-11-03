# 🚀 Tech Stack Recommendation System - Quick Reference

## 📋 What You Have Now

A complete AI-powered microservices system with:

- ✅ **Prolog Service** - Rule-based reasoning
- ✅ **ML Service** - Decision Trees, K-Means, Linear Regression
- ✅ **RL Service** - Q-Learning agent
- ✅ **Orchestrator** - Web interface + API gateway
- ✅ **Docker Setup** - Full containerization
- ✅ **Sample Data** - 30 projects for training
- ✅ **Documentation** - Complete guides

---

## 🎯 Quick Start (3 Steps)

### Option 1: Docker (Easiest)

```powershell
# 1. Navigate to project
cd "C:\Users\rmjvv\Desktop\AI LAB\TECH_STACK_MS"

# 2. Start everything
docker-compose up --build

# 3. Open browser
# http://localhost:5000
```

### Option 2: PowerShell Script

```powershell
# 1. Navigate to project
cd "C:\Users\rmjvv\Desktop\AI LAB\TECH_STACK_MS"

# 2. Run script
.\start.ps1

# 3. Choose option 1
```

### Option 3: Manual (Development)

```powershell
# Open 4 PowerShell windows and run:

# Window 1 - Prolog
cd services/prolog-service
pip install -r requirements.txt
python app.py

# Window 2 - ML
cd services/ml-service
pip install -r requirements.txt
python app.py

# Window 3 - RL
cd services/rl-service
pip install -r requirements.txt
python app.py

# Window 4 - Orchestrator
cd services/orchestrator
pip install -r requirements.txt
python app.py
```

---

## 📊 System Architecture

```
┌─────────────────────────────────────┐
│     User (Web Browser)              │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   Orchestrator (Flask Web App)      │
│         Port 5000                    │
└──┬────────┬────────┬─────────────┬──┘
   │        │        │             │
   ▼        ▼        ▼             ▼
┌──────┐ ┌─────┐ ┌─────┐    ┌──────────┐
│Prolog│ │  ML │ │  RL │    │   Data   │
│ 5001 │ │5002 │ │5003 │    │sample.csv│
└──────┘ └─────┘ └─────┘    └──────────┘
```

---

## 🔧 Service Details

| Service          | Port | Purpose              | Algorithm                                 |
| ---------------- | ---- | -------------------- | ----------------------------------------- |
| **Orchestrator** | 5000 | Web UI + Coordinator | Flask                                     |
| **Prolog**       | 5001 | Logic reasoning      | SWI-Prolog                                |
| **ML**           | 5002 | Pattern recognition  | Decision Tree, K-Means, Linear Regression |
| **RL**           | 5003 | Adaptive learning    | Q-Learning                                |

---

## 💡 How to Use

### 1. Via Web Interface

1. Open http://localhost:5000
2. Fill in project requirements
3. Click "Get Recommendation"
4. View results and rate recommendation

### 2. Via API

```powershell
$body = @{
    project_type = "web_app"
    team_size = 5
    budget = "medium"
    timeline = 6
    scalability_need = "high"
    security_level = "medium"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/recommend" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"
```

---

## 📚 Documentation Files

| File                      | Description                   |
| ------------------------- | ----------------------------- |
| `README.md`               | Main project overview         |
| `IMPLEMENTATION_GUIDE.md` | Detailed technical guide      |
| `TESTING_GUIDE.md`        | Complete testing instructions |
| `QUICK_REFERENCE.md`      | This file                     |

---

## 🧪 Quick Tests

### Test 1: Check if Running

```powershell
Invoke-RestMethod http://localhost:5000/health
```

### Test 2: Get Recommendation

```powershell
$body = '{"project_type":"web_app","team_size":5,"budget":"medium","timeline":6,"scalability_need":"high","security_level":"medium"}'
Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $body -ContentType "application/json"
```

### Test 3: Train Models

```powershell
Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post
Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body '{"episodes":100}' -ContentType "application/json"
```

---

## 🎯 Key Features

### Prolog Service (/reason)

- Rule-based logical inference
- Tech compatibility checking
- Expert knowledge encoding

### ML Service (/classify, /cluster, /predict_success)

- **Classification**: Predicts best tech for each category
- **Clustering**: Finds similar project patterns
- **Regression**: Predicts success probability

### RL Service (/recommend, /feedback)

- **Adaptive**: Learns from user feedback
- **Exploration**: Tries new recommendations
- **Exploitation**: Uses learned knowledge

---

## 📝 Input Format

```json
{
  "project_type": "web_app | mobile_api | enterprise_app | ...",
  "team_size": 1-100,
  "budget": "low | medium | high",
  "timeline": 1-24,
  "scalability_need": "low | medium | high",
  "security_level": "low | medium | high"
}
```

---

## 📤 Output Format

```json
{
  "final_recommendation": {
    "primary_recommendation": {
      "backend": "Django",
      "frontend": "React",
      "database": "PostgreSQL",
      "deployment": "Docker"
    },
    "confidence": 0.85,
    "success_score": 78.5,
    "explanation": "...",
    "alternatives": [...]
  }
}
```

---

## 🔍 Troubleshooting

### Problem: Port already in use

```powershell
# Find process using port
netstat -ano | findstr "5000"

# Kill process (replace PID)
taskkill /PID <pid> /F
```

### Problem: Services not responding

```powershell
# Check Docker containers
docker ps

# View logs
docker-compose logs

# Restart
docker-compose restart
```

### Problem: Models not trained

```powershell
# Train ML
Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post

# Train RL
Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body '{"episodes":100}' -ContentType "application/json"
```

---

## 📁 Project Structure

```
TECH_STACK_MS/
├── services/
│   ├── prolog-service/    # Logic programming
│   ├── ml-service/        # Machine learning
│   ├── rl-service/        # Reinforcement learning
│   └── orchestrator/      # Web app
├── data/
│   └── sample_projects.csv
├── docker-compose.yml
├── start.ps1              # Quick start script
└── *.md                   # Documentation
```

---

## 🎓 Technologies Used

### Languages

- Python 3.9+
- Prolog (SWI-Prolog)
- JavaScript (Frontend)

### Frameworks

- Flask (Web framework)
- scikit-learn (ML)
- NumPy (Numerical)

### Tools

- Docker & Docker Compose
- REST APIs
- HTML/CSS

---

## 🚀 Common Commands

### Docker

```bash
docker-compose up          # Start
docker-compose up -d       # Start background
docker-compose down        # Stop
docker-compose logs -f     # View logs
docker-compose restart     # Restart all
docker-compose ps          # List containers
```

### Testing

```powershell
# Health check
Invoke-RestMethod http://localhost:5000/health

# Get recommendation
Invoke-RestMethod -Uri "http://localhost:5000/recommend" -Method Post -Body $json -ContentType "application/json"

# Train models
Invoke-RestMethod -Uri "http://localhost:5002/train" -Method Post
Invoke-RestMethod -Uri "http://localhost:5003/train" -Method Post -Body '{"episodes":100}' -ContentType "application/json"
```

---

## 🎯 Next Steps

### For Testing

1. ✅ Start all services
2. ✅ Open web interface
3. ✅ Submit test requests
4. ✅ Verify responses
5. ✅ Test feedback loop

### For Development

1. ✅ Add more training data
2. ✅ Tune model parameters
3. ✅ Add more tech options
4. ✅ Improve UI/UX
5. ✅ Add authentication

### For Deployment

1. ✅ Configure environment variables
2. ✅ Set up production database
3. ✅ Add monitoring
4. ✅ Set up CI/CD
5. ✅ Deploy to cloud

---

## 📞 Support

### Check Logs

```bash
docker-compose logs -f [service-name]
```

### Restart Service

```bash
docker-compose restart [service-name]
```

### Full Reset

```bash
docker-compose down
docker-compose up --build
```

---

## ✨ Features Summary

| Feature           | Status | Description       |
| ----------------- | ------ | ----------------- |
| Prolog Reasoning  | ✅     | Rule-based logic  |
| ML Classification | ✅     | Decision Trees    |
| ML Clustering     | ✅     | K-Means           |
| ML Regression     | ✅     | Linear Regression |
| RL Q-Learning     | ✅     | Adaptive agent    |
| Web Interface     | ✅     | User-friendly UI  |
| REST APIs         | ✅     | All services      |
| Docker            | ✅     | Containerized     |
| Feedback Loop     | ✅     | User ratings      |
| Documentation     | ✅     | Complete guides   |

---

## 🎉 Success Indicators

Your system is working correctly if:

- ✅ All 4 services start without errors
- ✅ Health check returns "healthy" for all
- ✅ Web interface loads at localhost:5000
- ✅ Recommendations are returned in < 2 seconds
- ✅ Confidence scores are reasonable (0.5-1.0)
- ✅ Feedback updates RL agent statistics
- ✅ Different inputs produce different recommendations

---

## 📊 Performance Targets

| Metric        | Target | Acceptable |
| ------------- | ------ | ---------- |
| Response Time | < 1s   | < 3s       |
| ML Accuracy   | > 90%  | > 75%      |
| RL Confidence | > 0.8  | > 0.5      |
| Success Score | > 80   | > 60       |
| Uptime        | 99%    | > 95%      |

---

**🎯 You're all set! Start the system and explore! 🚀**

For detailed information, see:

- Technical details → `IMPLEMENTATION_GUIDE.md`
- Testing instructions → `TESTING_GUIDE.md`
- Project overview → `README.md`
