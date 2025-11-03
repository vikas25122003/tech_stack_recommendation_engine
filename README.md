# Tech Stack Recommendation System

An intelligent decision-making system that integrates **Prolog**, **Machine Learning**, and **Reinforcement Learning** into a modular microservices architecture for recommending optimal technology stacks.

## 🎯 Project Overview

This system uses multiple AI techniques to recommend the best technology stack for your project:

- **Prolog Service**: Rule-based logical reasoning for tech compatibility
- **ML Service**: Machine Learning models for pattern recognition
  - Decision Tree Classifier for tech stack classification
  - K-Means Clustering for finding similar projects
  - Linear Regression for success prediction
- **RL Service**: Q-Learning agent that learns from user feedback
- **Orchestrator**: Flask web application that combines all services

## 🏗️ Architecture

```
User Interface (Flask Web App)
        ↓
Orchestrator Service (Port 5000)
        ↓
    ┌───┴───┬───────┬─────────┐
    ↓       ↓       ↓         ↓
Prolog   ML      RL
Service  Service Service
(5001)   (5002)  (5003)
```

## 📁 Project Structure

```
TECH_STACK_MS/
├── services/
│   ├── prolog-service/       # Rule-based reasoning
│   │   ├── app.py
│   │   ├── rules.pl
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── ml-service/           # Machine Learning
│   │   ├── app.py
│   │   ├── models/
│   │   │   ├── classifier.py
│   │   │   ├── clustering.py
│   │   │   └── regression.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── rl-service/           # Reinforcement Learning
│   │   ├── app.py
│   │   ├── agent.py
│   │   ├── environment.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── orchestrator/         # Main web interface
│       ├── app.py
│       ├── templates/
│       ├── requirements.txt
│       └── Dockerfile
├── data/
│   └── sample_projects.csv
├── docker-compose.yml
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Docker and Docker Compose installed
- Or Python 3.9+ (for local development)

### Option 1: Docker (Recommended)

1. **Build and start all services:**

```bash
docker-compose build
docker-compose up
```

2. **Access the application:**

```
http://localhost:5000
```

3. **Stop the services:**

```bash
docker-compose down
```

### Option 2: Local Development

#### Install SWI-Prolog (for Prolog service)

- Windows: Download from https://www.swi-prolog.org/download/stable
- Linux: `sudo apt-get install swi-prolog`
- Mac: `brew install swi-prolog`

#### Start each service:

**Terminal 1 - Prolog Service:**

```bash
cd services/prolog-service
pip install -r requirements.txt
python app.py
```

**Terminal 2 - ML Service:**

```bash
cd services/ml-service
pip install -r requirements.txt
python app.py
```

**Terminal 3 - RL Service:**

```bash
cd services/rl-service
pip install -r requirements.txt
python app.py
```

**Terminal 4 - Orchestrator:**

```bash
cd services/orchestrator
pip install -r requirements.txt
python app.py
```

## 📊 API Endpoints

### Orchestrator (Port 5000)

- `GET /` - Main web interface
- `POST /recommend` - Get tech stack recommendation
- `POST /feedback` - Submit user feedback
- `GET /health` - Check service health

### Prolog Service (Port 5001)

- `POST /reason` - Get rule-based recommendations
- `POST /validate` - Validate tech stack compatibility

### ML Service (Port 5002)

- `POST /train` - Train ML models
- `POST /classify` - Classify tech stack
- `POST /cluster` - Find similar projects
- `POST /predict_success` - Predict project success

### RL Service (Port 5003)

- `POST /recommend` - Get RL-based recommendation
- `POST /feedback` - Submit feedback for learning
- `POST /train` - Train RL agent
- `GET /statistics` - Get agent statistics

## 🧪 Testing the System

### Example API Request:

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

### Training the Models:

```bash
# Train ML models
curl -X POST http://localhost:5002/train

# Train RL agent
curl -X POST http://localhost:5003/train -H "Content-Type: application/json" -d '{"episodes": 100}'
```

## 🎓 How It Works

### 1. Prolog Service

- Encodes expert knowledge as logical rules
- Performs logical inference for tech compatibility
- Provides reasoning-based recommendations

### 2. Machine Learning Service

- **Classifier**: Decision Tree predicts optimal tech choices
- **Clustering**: K-Means groups similar projects
- **Regression**: Linear Regression predicts success probability

### 3. Reinforcement Learning Service

- Q-Learning agent learns optimal recommendations
- Updates based on user feedback (1-5 star ratings)
- Balances exploration vs exploitation

### 4. Orchestrator

- Combines all AI recommendations
- Weights and merges results
- Provides unified interface

## 📈 Features

- ✅ Multi-AI system integration (Prolog + ML + RL)
- ✅ Microservices architecture with REST APIs
- ✅ Docker containerization
- ✅ Interactive web interface
- ✅ User feedback learning
- ✅ Real-time recommendations
- ✅ Explainable AI (reasoning provided)

## 🛠️ Technology Stack

**Backend:**

- Flask (Python web framework)
- SWI-Prolog (Logic programming)
- scikit-learn (Machine Learning)
- NumPy (Numerical computing)

**Frontend:**

- HTML5, CSS3, JavaScript
- Responsive design

**DevOps:**

- Docker & Docker Compose
- REST APIs

## 📝 Dataset

The system uses `data/sample_projects.csv` with 30 sample projects containing:

- Project type, team size, budget, timeline
- Scalability needs, security level
- Recommended tech stacks (backend, frontend, database, deployment)

## 🔄 System Workflow

1. User enters project requirements via web form
2. Orchestrator sends requests to all services
3. Prolog applies logical rules
4. ML models analyze patterns
5. RL agent provides learned recommendation
6. Results are combined and displayed
7. User provides feedback
8. RL agent learns and improves

## 📊 Performance Metrics

- **ML Accuracy**: ~85-95% (depends on training data)
- **RL Confidence**: Increases with feedback
- **Response Time**: < 2 seconds for full recommendation

## 🤝 Contributing

This is an academic project demonstrating AI integration patterns.

## 📄 License

This project is for educational purposes.

## 🎯 Future Enhancements

- [ ] Add more ML algorithms
- [ ] Implement Deep Q-Networks (DQN)
- [ ] Add database for persistent storage
- [ ] Implement authentication
- [ ] Add project outcome tracking
- [ ] Expand tech stack options
- [ ] Add real-world project data

## 👨‍💻 Author

AI Lab Project - Tech Stack Recommendation System

---

**Note**: Make sure all services are running before accessing the web interface. Use Docker Compose for easiest setup!
