# System Architecture Diagrams

## 🏗️ High-Level Architecture

```
┌───────────────────────────────────────────────────────────────┐
│                                                               │
│                         USER INTERFACE                        │
│                      (Web Browser / API)                      │
│                                                               │
└──────────────────────┬────────────────────────────────────────┘
                       │
                       │ HTTP Request
                       │
                       ▼
┌───────────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR SERVICE                       │
│                      (Flask - Port 5000)                      │
│                                                               │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  • Receives user requests                               │ │
│  │  • Coordinates all AI services                          │ │
│  │  • Combines recommendations                             │ │
│  │  • Returns unified response                             │ │
│  └─────────────────────────────────────────────────────────┘ │
└───┬──────────────────┬──────────────────┬────────────────┬───┘
    │                  │                  │                │
    │                  │                  │                │
    ▼                  ▼                  ▼                ▼
┌─────────┐      ┌──────────┐      ┌──────────┐    ┌──────────┐
│ PROLOG  │      │    ML    │      │    RL    │    │   DATA   │
│ SERVICE │      │ SERVICE  │      │ SERVICE  │    │  SOURCE  │
│         │      │          │      │          │    │          │
│Port 5001│      │Port 5002 │      │Port 5003 │    │ CSV File │
└─────────┘      └──────────┘      └──────────┘    └──────────┘
     │                │                  │                │
     │                │                  │                │
     ▼                ▼                  ▼                ▼
┌─────────┐      ┌──────────┐      ┌──────────┐    ┌──────────┐
│  Rules  │      │  Models  │      │ Q-Table  │    │ Projects │
│rules.pl │      │  .pkl    │      │  .json   │    │   .csv   │
└─────────┘      └──────────┘      └──────────┘    └──────────┘
```

---

## 🔄 Request Flow

```
User Submits Form
        │
        ├─ project_type: "web_app"
        ├─ team_size: 5
        ├─ budget: "medium"
        ├─ timeline: 6
        ├─ scalability_need: "high"
        └─ security_level: "medium"
        │
        ▼
┌───────────────────────────────────────────────┐
│           ORCHESTRATOR                        │
│   POST /recommend                             │
└───────────────────────────────────────────────┘
        │
        ├──────────────┬──────────────┬──────────────┐
        │              │              │              │
        ▼              ▼              ▼              ▼
  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
  │ PROLOG  │    │   ML    │    │   RL    │    │  DATA   │
  │ /reason │    │/classify│    │/recommend│   │         │
  └─────────┘    │/cluster │    └─────────┘    └─────────┘
        │        │/predict │         │
        │        └─────────┘         │
        │              │              │
        ▼              ▼              ▼
  ┌─────────┐    ┌─────────┐    ┌─────────┐
  │ Rules   │    │ Models  │    │ Agent   │
  │ Logic   │    │ Predict │    │ Learn   │
  └─────────┘    └─────────┘    └─────────┘
        │              │              │
        │              │              │
        └──────────────┴──────────────┘
                       │
                       ▼
              ┌────────────────┐
              │   COMBINE      │
              │   RESULTS      │
              └────────────────┘
                       │
                       ▼
              ┌────────────────┐
              │   RESPONSE     │
              │   TO USER      │
              └────────────────┘
```

---

## 🧠 AI Services Detail

```
┌──────────────────────────────────────────────────────────────┐
│                     PROLOG SERVICE                           │
├──────────────────────────────────────────────────────────────┤
│  INPUT: Project requirements                                 │
│  ├─ Facts: technology(django, backend, python)               │
│  ├─ Rules: recommend_backend(Type, Scale, Backend)           │
│  └─ Inference: Query knowledge base                          │
│  OUTPUT: Rule-based recommendation + reasoning               │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                     ML SERVICE                               │
├──────────────────────────────────────────────────────────────┤
│  INPUT: Feature vector [team_size, budget, ...]             │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  DECISION TREE CLASSIFIER                           │    │
│  │  ├─ Predict Backend                                 │    │
│  │  ├─ Predict Frontend                                │    │
│  │  ├─ Predict Database                                │    │
│  │  └─ Predict Deployment                              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  K-MEANS CLUSTERING                                 │    │
│  │  ├─ Find similar projects (5 clusters)              │    │
│  │  └─ Return cluster tech pattern                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  LINEAR REGRESSION                                  │    │
│  │  ├─ Predict success score (0-100)                   │    │
│  │  └─ Rating (Excellent/Good/Average/Poor)            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  OUTPUT: Predictions + Patterns + Success score             │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                     RL SERVICE                               │
├──────────────────────────────────────────────────────────────┤
│  INPUT: Project requirements (state)                         │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Q-LEARNING AGENT                                   │    │
│  │  ├─ State: [team, budget, timeline, scale, sec, type]│   │
│  │  ├─ Actions: 20 tech stack combinations             │    │
│  │  ├─ Policy: ε-greedy (explore vs exploit)           │    │
│  │  └─ Q-Table: State-action value estimates           │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ENVIRONMENT                                        │    │
│  │  ├─ Calculate reward (compatibility, cost, etc)     │    │
│  │  └─ Simulate outcomes                               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  LEARNING                                           │    │
│  │  ├─ User feedback (1-5 stars) → Reward              │    │
│  │  └─ Update Q-values                                 │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  OUTPUT: Adaptive recommendation + confidence               │
└──────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
┌─────────────┐
│   CSV File  │
│   30 rows   │
└──────┬──────┘
       │
       │ Load
       ▼
┌────────────────────────────────────────────┐
│           ML TRAINING                      │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │  Encode Features                     │ │
│  │  ├─ budget: low→1, medium→2, high→3  │ │
│  │  ├─ scalability: low→1, med→2, hi→3  │ │
│  │  └─ project_type: encode labels      │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │  Split Data (80/20)                  │ │
│  │  ├─ Training: 24 samples             │ │
│  │  └─ Testing: 6 samples               │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │  Train Models                        │ │
│  │  ├─ Decision Tree                    │ │
│  │  ├─ K-Means                          │ │
│  │  └─ Linear Regression                │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │  Save Models                         │ │
│  │  ├─ classifier_model.pkl             │ │
│  │  ├─ clustering_model.pkl             │ │
│  │  └─ regression_model.pkl             │ │
│  └──────────────────────────────────────┘ │
└────────────────────────────────────────────┘
       │
       │ Models ready
       ▼
┌────────────────────────────────────────────┐
│         PREDICTION PHASE                   │
│                                            │
│  User Input → Features → Model → Output   │
└────────────────────────────────────────────┘
```

---

## 🔄 RL Learning Loop

```
┌─────────────────────────────────────────────────────────┐
│                  INITIAL STATE                          │
│   Q-Table: Empty (all zeros)                           │
│   Epsilon: 1.0 (100% exploration)                      │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              USER INTERACTION                           │
│  1. System recommends tech stack                       │
│  2. User rates recommendation (1-5 stars)              │
│  3. Convert rating to reward (-1 to +1)                │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Q-VALUE UPDATE                             │
│  Q(s,a) ← Q(s,a) + α[r + γ·max(Q(s',a')) - Q(s,a)]    │
│                                                         │
│  Where:                                                 │
│  - s: current state (project requirements)             │
│  - a: action taken (tech stack recommended)            │
│  - r: reward (user rating)                             │
│  - α: learning rate (0.1)                              │
│  - γ: discount factor (0.95)                           │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│         EPSILON DECAY (Exploration → Exploitation)     │
│  ε ← ε × 0.995                                         │
│  (1.0 → 0.5 → 0.1 → 0.01)                             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              IMPROVED AGENT                             │
│  - Better recommendations                               │
│  - Higher confidence                                    │
│  - More exploitation, less exploration                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     └─────────┐
                               │ Repeat
                               ▼
                      (Back to User Interaction)
```

---

## 🎯 Recommendation Combination Strategy

```
┌─────────────────────────────────────────────────────────────┐
│                  ORCHESTRATOR LOGIC                         │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
              ▼               ▼               ▼
        ┌─────────┐     ┌─────────┐    ┌─────────┐
        │ PROLOG  │     │   ML    │    │   RL    │
        │ Result  │     │ Results │    │ Result  │
        └─────────┘     └─────────┘    └─────────┘
              │               │               │
              │               │               │
              └───────────────┼───────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ WEIGHT & COMBINE │
                    └──────────────────┘
                              │
              ┌───────────────┴───────────────┐
              │                               │
              ▼                               ▼
    ┌──────────────────┐          ┌──────────────────┐
    │ PRIMARY STACK    │          │  ALTERNATIVES    │
    │ (from RL)        │          │  (from Prolog/ML)│
    └──────────────────┘          └──────────────────┘
              │                               │
              └───────────────┬───────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ CALCULATE        │
                    │ CONFIDENCE       │
                    │ (average of all) │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ BUILD            │
                    │ EXPLANATION      │
                    │ (from all sources)│
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ FINAL RESPONSE   │
                    └──────────────────┘
```

---

## 📦 Docker Container Network

```
┌──────────────────────────────────────────────────────────┐
│              Docker Network: tech-stack-network          │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │  orchestrator:5000                                 │ │
│  │  ├─ Depends on: prolog, ml, rl                     │ │
│  │  ├─ Volume: ./services/orchestrator:/app           │ │
│  │  └─ Env: SERVICE_URLS                              │ │
│  └────────────────────────────────────────────────────┘ │
│               │          │          │                    │
│               ▼          ▼          ▼                    │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                │
│  │ prolog   │ │    ml    │ │    rl    │                │
│  │  :5001   │ │  :5002   │ │  :5003   │                │
│  └──────────┘ └──────────┘ └──────────┘                │
│       │              │             │                     │
│       ▼              ▼             ▼                     │
│  ┌─────────┐  ┌──────────┐  ┌─────────┐               │
│  │rules.pl │  │models/   │  │q_table  │               │
│  │         │  │  .pkl    │  │  .json  │               │
│  └─────────┘  └──────────┘  └─────────┘               │
│                     │                                    │
│                     ▼                                    │
│              ┌─────────────┐                            │
│              │   data/     │                            │
│              │sample.csv   │                            │
│              └─────────────┘                            │
└──────────────────────────────────────────────────────────┘
         │
         └─ Port Mappings:
            ├─ 5000:5000 (Orchestrator)
            ├─ 5001:5001 (Prolog)
            ├─ 5002:5002 (ML)
            └─ 5003:5003 (RL)
```

---

## 🔐 Security & Communication

```
┌─────────────────────────────────────────────────────────┐
│                   EXTERNAL ACCESS                       │
│              (http://localhost:5000)                    │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP
                     ▼
┌─────────────────────────────────────────────────────────┐
│              ORCHESTRATOR (Public)                      │
│  ├─ Port 5000 exposed to host                          │
│  └─ CORS enabled                                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Internal Docker Network
                     │ (tech-stack-network)
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   PROLOG    │ │     ML      │ │     RL      │
│  (Internal) │ │  (Internal) │ │  (Internal) │
│   :5001     │ │   :5002     │ │   :5003     │
└─────────────┘ └─────────────┘ └─────────────┘
     │               │               │
     └───────────────┴───────────────┘
                     │
              ┌──────▼─────┐
              │  Volumes   │
              │  (Shared)  │
              └────────────┘
```

---

This diagram shows the complete system architecture and data flow!
