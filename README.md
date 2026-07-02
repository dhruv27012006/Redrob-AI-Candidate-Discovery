# 🚀 Redrob AI Candidate Discovery

> An AI-powered Candidate Discovery and Ranking System that intelligently matches candidates with Job Descriptions using Semantic Search, Feature Engineering, and Explainable AI.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📌 Overview

Redrob AI Candidate Discovery is an intelligent recruitment assistant designed for the **Redrob AI Candidate Discovery Challenge**.

Instead of relying only on keyword matching, our system combines:

- Semantic AI-based similarity search
- Feature Engineering
- Multi-factor Candidate Scoring
- Explainable AI
- Interactive Dashboard

to identify and rank the most relevant candidates for any given Job Description.

---

# ✨ Features

## 📄 Intelligent JD Analysis
- Accepts Job Description input
- Extracts semantic meaning using embeddings

## 👨‍💼 Candidate Discovery
- Parses candidate profiles
- Retrieves relevant candidates
- Removes duplicate profiles

## 🧠 AI-Based Ranking
Ranks candidates using multiple signals including:

- Experience
- Skills
- Education
- Certifications
- Career Stability
- Languages
- GitHub Activity
- Recruiter Engagement
- Profile Quality
- Semantic Similarity with JD

## 📊 Dashboard

Interactive frontend displaying:

- Top Ranked Candidates
- Candidate Scores
- Leaderboard
- Ranking Statistics
- Ranking Explanation

## 📤 Export Support

Generate outputs in:

- CSV
- JSON
- Excel (.xlsx)

---

# 🏗️ System Architecture

```
                Job Description
                       │
                       ▼
              Semantic Embedding
                       │
                       ▼
         Candidate Profile Parser
                       │
                       ▼
          Feature Engineering Layer
                       │
                       ▼
        Multi-Factor Candidate Ranking
                       │
                       ▼
          Explainable AI Reasoning
                       │
                       ▼
      Dashboard + Exported Results
```

---

# 🧠 Ranking Methodology

Each candidate receives a final score using multiple weighted signals.

### Candidate Signals

- Experience Score
- Skill Score
- Education Score
- Career Stability
- Certification Score
- Language Score
- Profile Quality
- Recruiter Engagement
- Activity Score
- GitHub Score
- Semantic Similarity Score

The candidates are:

1. Parsed
2. Feature Engineered
3. Ranked
4. Filtered
5. Normalized
6. Assigned Final Rank

---

# 📂 Project Structure

```
Redrob-AI-Candidate-Discovery
│
├── backend
│   ├── app.py
│   ├── config.py
│   ├── services
│   ├── routes
│   ├── utils
│   ├── data
│   ├── models
│   └── output
│
├── frontend
│   ├── src
│   ├── public
│   ├── package.json
│   └── vite.config.js
│
├── README.md
└── .gitignore
```

---

# ⚙️ Tech Stack

## Backend

- Python
- FastAPI
- Pandas
- NumPy
- Pydantic
- Uvicorn

## Frontend

- React
- Vite
- Axios
- CSS

## AI / ML

- Sentence Transformers
- Semantic Embeddings
- Feature Engineering

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/dhruv27012006/Redrob-AI-Candidate-Discovery.git

cd Redrob-AI-Candidate-Discovery
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python -m uvicorn app:app --reload
```

Backend runs on

```
http://127.0.0.1:8000
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on

```
http://localhost:5173
```

---

# 📊 Outputs

The application automatically generates:

- submission.csv
- submission.json
- submission.xlsx
- leaderboard.csv
- top_100_candidates.csv
- debug_report.json

---

# 📈 Workflow

```
Job Description
        │
        ▼
Candidate Parsing
        │
        ▼
Feature Engineering
        │
        ▼
Semantic Similarity
        │
        ▼
Ranking Algorithm
        │
        ▼
Explainable AI
        │
        ▼
Dashboard
        │
        ▼
Export Results
```

---

# 💡 Key Highlights

✅ AI-Powered Candidate Ranking

✅ Semantic Search

✅ Explainable Recommendations

✅ FastAPI REST API

✅ React Dashboard

✅ Export Results

✅ Modular Architecture

---

# 📸 Screenshots

> Add screenshots of:

- Home Page
- Dashboard
- Candidate Ranking
- Leaderboard
- Export Results

---

# 🔗 GitHub Repository

https://github.com/dhruv27012006/Redrob-AI-Candidate-Discovery

---

# 👨‍💻 Team

## The Debuggers

**Project**

Redrob AI Candidate Discovery

**Challenge**

Redrob AI Candidate Discovery Challenge

---

# 📜 License

This project is developed for educational and hackathon purposes.

---

## ⭐ If you like this project, consider giving it a Star on GitHub!
