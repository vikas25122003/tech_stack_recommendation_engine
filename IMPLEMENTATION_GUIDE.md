# Tech Stack Recommendation System - Implementation Guide

## 🎯 Project Summary

This project implements an **Intelligent Decision-Making System** that integrates:

- **Prolog**: Logic programming for rule-based reasoning
- **Machine Learning**: Classification, Clustering, and Regression algorithms
- **Reinforcement Learning**: Q-Learning agent for adaptive recommendations
- **Microservices Architecture**: 4 independent services communicating via REST APIs
- **Docker**: Containerization for reproducible deployment

---

## 📊 System Components

### 1. Prolog Service (Port 5001)

**Purpose**: Rule-based logical reasoning for tech stack compatibility

**Key Features**:

- Knowledge base with facts about technologies
- Compatibility rules between tech components
- Logical inference for recommendations
- Fallback logic when Prolog is unavailable

**Technologies Used**:

- SWI-Prolog (logic programming engine)
- PySwip (Python-Prolog bridge)
- Flask (REST API)

**API Endpoints**:

- `POST /reason` - Get rule-based recommendations
- `POST /validate` - Validate tech stack compatibility
- `GET /health` - Service health check

### 2. Machine Learning Service (Port 5002)

**Purpose**: Pattern recognition and predictive analytics

**ML Algorithms Implemented**:

#### a) Decision Tree Classifier

- Predicts optimal backend, frontend, database, and deployment
- Trained on historical project data
- Provides confidence scores

#### b) K-Means Clustering

- Groups similar projects into clusters
- Identifies common tech patterns
- Recommends based on similar project clusters

#### c) Linear Regression

- Predicts project success score (0-100)
- Analyzes tech stack effectiveness
- Provides success rating (Excellent/Good/Average/Poor)

**Technologies Used**:

- scikit-learn (ML library)
- pandas (data processing)
- NumPy (numerical computing)
- Flask (REST API)

**API Endpoints**:

- `POST /train` - Train all ML models
- `POST /classify` - Get classification predictions
- `POST /cluster` - Find similar projects
- `POST /predict_success` - Predict success probability

### 3. Reinforcement Learning Service (Port 5003)

**Purpose**: Adaptive learning from user feedback

**RL Implementation**:

- **Algorithm**: Q-Learning (tabular)
- **State**: Project requirements (6 features)
- **Actions**: 20 pre-defined tech stack combinations
- **Reward**: Based on compatibility, budget, scalability, team size
- **Learning**: Updates Q-values from user ratings (1-5 stars)

**Technologies Used**:

- NumPy (Q-table and computations)
- Custom Environment (tech stack domain)
- Flask (REST API)

**API Endpoints**:

- `POST /recommend` - Get RL-based recommendation
- `POST /feedback` - Submit user feedback for learning
- `POST /train` - Train agent with simulated episodes
- `GET /statistics` - Get training statistics
- `GET /tech_stacks` - List all tech combinations

### 4. Orchestrator Service (Port 5000)

**Purpose**: Web interface and service coordination

**Key Features**:

- User-friendly web interface
- Coordinates all AI services
- Combines recommendations intelligently
- Handles service failures gracefully
- Collects and forwards user feedback

**Technologies Used**:

- Flask (web framework)
- HTML/CSS/JavaScript (frontend)
- Requests (HTTP client)

**API Endpoints**:

- `GET /` - Main web interface
- `POST /recommend` - Get combined recommendation
- `POST /feedback` - Submit user feedback
- `POST /train_ml` - Trigger ML training
- `POST /train_rl` - Trigger RL training
- `GET /health` - Check all services health

---

## 🔄 System Workflow

```
1. User Input
   ↓
2. Orchestrator receives request
   ↓
3. Parallel requests to all services:
   ├─ Prolog: Rule-based reasoning
   ├─ ML: Classification, Clustering, Success prediction
   └─ RL: Adaptive recommendation
   ↓
4. Orchestrator combines results:
   - Primary: RL recommendation
   - Support: Prolog logic + ML patterns
   - Confidence: Weighted average
   ↓
5. Display results to user
   ↓
6. User provides feedback (1-5 stars)
   ↓
7. RL agent learns and improves
```

---

## 📈 Data Flow

### Input Features

```json
{
  "project_type": "web_app | mobile_api | enterprise_app | ...",
  "team_size": 1-100,
  "budget": "low | medium | high",
  "timeline": 1-24 (months),
  "scalability_need": "low | medium | high",
  "security_level": "low | medium | high"
}
```

### Output Structure

```json
{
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
```

---

## 🚀 Deployment Options

### Option 1: Docker (Production)

```bash
# Build and start
docker-compose up --build

# Stop
docker-compose down

# View logs
docker-compose logs -f
```

### Option 2: Local Development

```bash
# Terminal 1 - Prolog
cd services/prolog-service
pip install -r requirements.txt
python app.py

# Terminal 2 - ML
cd services/ml-service
pip install -r requirements.txt
python app.py

# Terminal 3 - RL
cd services/rl-service
pip install -r requirements.txt
python app.py

# Terminal 4 - Orchestrator
cd services/orchestrator
pip install -r requirements.txt
python app.py
```

### Option 3: PowerShell Script (Windows)

```powershell
.\start.ps1
```

---

## 📊 Dataset

**File**: `data/sample_projects.csv`

**Samples**: 30 projects

**Features**:

- project_type
- team_size
- budget
- timeline
- scalability_need
- security_level

**Labels** (targets):

- backend (Django, Flask, FastAPI, Node.js, Spring Boot)
- frontend (React, Vue, Angular, Svelte)
- database (PostgreSQL, MongoDB, MySQL, Redis, SQLite)
- deployment (Docker, Kubernetes, AWS, Heroku)
- testing (PyTest, Jest, Selenium, JUnit)

---

## 🧪 Testing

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

### Train Models

```bash
# ML
curl -X POST http://localhost:5002/train

# RL
curl -X POST http://localhost:5003/train \
  -H "Content-Type: application/json" \
  -d '{"episodes": 100}'
```

### Submit Feedback

```bash
curl -X POST http://localhost:5003/feedback \
  -H "Content-Type: application/json" \
  -d '{
    "project_requirements": {...},
    "action": 0,
    "user_rating": 5
  }'
```

---

## 🎓 Key Concepts

### Prolog Logic

- **Facts**: Basic truths (e.g., `technology(django, backend, python)`)
- **Rules**: Logical implications (e.g., `compatible(Backend, Database) :- ...`)
- **Queries**: Questions to prove (e.g., `recommend_backend(web_app, high, Backend)`)

### Machine Learning

- **Supervised Learning**: Decision Trees learn from labeled data
- **Unsupervised Learning**: K-Means finds patterns without labels
- **Regression**: Predicts continuous values (success score)

### Reinforcement Learning

- **Q-Learning**: Learn value of state-action pairs
- **Exploration vs Exploitation**: Balance trying new vs using best known
- **Reward Shaping**: Design rewards to guide learning
- **Epsilon-Greedy**: ε probability of random action

---

## 📊 Performance Metrics

### ML Models

- **Classifier Accuracy**: 85-95% (depends on training data)
- **Clustering Inertia**: Lower is better (compactness)
- **Regression R²**: 0.7-0.9 (goodness of fit)

### RL Agent

- **Episodes**: Number of training iterations
- **Epsilon**: Exploration rate (1.0 → 0.01)
- **Q-Values**: State-action value estimates
- **Average Reward**: Mean reward over recent episodes

---

## 🔧 Configuration

### Environment Variables

```bash
PROLOG_SERVICE=http://prolog-service:5001
ML_SERVICE=http://ml-service:5002
RL_SERVICE=http://rl-service:5003
DATA_PATH=/data/sample_projects.csv
```

### Model Persistence

- ML models: Saved as `.pkl` files in `trained_models/`
- RL Q-table: Saved as `q_table.json`
- Auto-loads on service restart

---

## 🚨 Troubleshooting

### Service Not Starting

```bash
# Check port availability
netstat -an | findstr "5000 5001 5002 5003"

# Check Docker status
docker ps

# View service logs
docker-compose logs [service-name]
```

### Prolog Not Working

- Install SWI-Prolog: https://www.swi-prolog.org/download/stable
- Service uses fallback logic if Prolog unavailable

### Models Not Trained

```bash
# Auto-trains on startup if data exists
# Manual training:
curl -X POST http://localhost:5002/train
curl -X POST http://localhost:5003/train -d '{"episodes":100}'
```

---

## 📚 Learning Resources

### Prolog

- SWI-Prolog Documentation: https://www.swi-prolog.org/
- Learn Prolog Now: http://www.learnprolognow.org/

### Machine Learning

- scikit-learn: https://scikit-learn.org/
- Decision Trees: https://scikit-learn.org/stable/modules/tree.html
- K-Means: https://scikit-learn.org/stable/modules/clustering.html

### Reinforcement Learning

- Q-Learning Tutorial: https://www.geeksforgeeks.org/q-learning-in-python/
- Sutton & Barto Book: http://incompleteideas.net/book/the-book.html

### Microservices

- Flask: https://flask.palletsprojects.com/
- Docker: https://docs.docker.com/

---

## 🎯 Project Highlights

✅ **Multi-AI Integration**: Combines 3 different AI paradigms
✅ **Real-world Application**: Solves actual tech stack decision problem
✅ **Microservices**: Production-ready architecture
✅ **Containerization**: Docker for easy deployment
✅ **Interactive Learning**: RL agent improves from feedback
✅ **Explainable AI**: Provides reasoning for recommendations
✅ **Scalable Design**: Easy to add more services/algorithms
✅ **REST APIs**: Standard communication protocol

---

## 📝 Future Enhancements

1. **Deep Learning**: Replace Q-Learning with Deep Q-Networks (DQN)
2. **Database**: Add PostgreSQL for persistent storage
3. **Authentication**: User accounts and history tracking
4. **More Algorithms**: Random Forest, Neural Networks, etc.
5. **Real Data**: Collect actual project outcomes
6. **A/B Testing**: Compare different recommendation strategies
7. **CI/CD**: Automated testing and deployment
8. **Monitoring**: Prometheus + Grafana for metrics

---

## 👥 Credits

**Project Type**: Academic AI Integration Project
**Technologies**: Prolog, ML, RL, Flask, Docker
**Architecture**: Microservices with REST APIs

---

**Enjoy exploring the system! 🚀**
