# Telecom Churn Analytics Project 🚀

**An End-to-End, Containerized AI Application for Proactive Customer Retention.**

![Python](https://img.shields.io/badge/Python-3.9-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Production-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Docker](https://img.shields.io/badge/Docker-Microservices-blue)
![Ollama](https://img.shields.io/badge/Ollama-GenAI-orange)
![XGBoost](https://img.shields.io/badge/XGBoost-Gradient%20Boosting-purple)

---

## 📖 Executive Summary
This project demonstrates a production-grade approach to solving a classic business problem: **Customer Churn**. Instead of stopping at a simple prediction, it closes the loop by generating actionable, **AI-driven retention strategies**.

Designed with **Operational Excellence** and **Mathematical Rigor** in mind, it bridges the gap between raw data and business impact.

### Key Features
*   **⚖️ Handling Imbalance:** Uses **SMOTE** and class-weighted learning to accurately detect churners in highly imbalanced datasets (similar to fraud/anomaly detection scenarios).
*   **🧠 Explainable AI (XAI):** Integrates **SHAP (SHapley Additive exPlanations)** values to provide "Truth-Seeking" transparency—telling stakeholders *exactly* why a specific customer is at risk.
*   **🤖 Generative Action:** Leverages a local LLM (**Llama 3 via Ollama**) to instantly draft personalized retention emails based on the specific churn factors (e.g., "High Monthly Charges").
*   **🐳 Fully Containerized:** A "works on my machine" guarantee. The entire stack (Frontend, Backend, AI) spins up with a single `docker compose` command.

---

## 🏗 System Architecture

The application is architected as a set of loosely coupled microservices:

1.  **Backend (The Brain):** A **FastAPI** service that handles inference requests. It orchestrates the XGBoost model for prediction and delegates generation tasks to the LLM.
    *   *Tech:* Python, Scikit-Learn, XGBoost, Uvicorn, **uv** (for lightning-fast builds).
2.  **Frontend (The Interface):** A **Streamlit** dashboard enabling non-technical stakeholders (Sales, CS) to interact with the model.
    *   *Tech:* Streamlit, Requests.
3.  **AI Service (The Creative Engine):** A containerized **Ollama** instance serving Llama 3. It runs entirely locally, ensuring data privacy and zero external API costs.
    *   *Tech:* Ollama, Llama 3.

---

## 🚀 Quick Start

### Prerequisites
*   **Docker Desktop** (must be running).
*   **Git**.

### One-Command Deployment
No local Python environment is needed. Run:

```bash
docker compose up --build -d
```

> **Note:** The first launch will automatically pull the LLM model (~2GB). This is handled by a custom entrypoint script to ensure a seamless "Zero-Touch" developer experience.

### Access the Services
*   **Interactive Dashboard:** [http://localhost:8501](http://localhost:8501)
*   **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🧪 Technical Highlights for Reviewers

### 1. Robust Engineering (DX)
We use **uv** inside our Docker containers. This modern package manager replaces pip/poetry for significantly faster build times and deterministic dependency resolution.

### 2. Strategic Modeling
The model isn't just optimizing for accuracy. It prioritizes **Recall** for high-value segments, acknowledging that the cost of missing a churning customer (False Negative) is often higher than a false alarm.

### 3. "Minimum Effort" Complexity
We avoid over-engineering. The solution uses a lightweight XGBoost model for the core classification (efficient, tabular-native) and only invokes the heavy LLM for the qualitative task (email generation), optimizing compute resources.

---

## 📂 Project Structure

```text
.
├── docker-compose.yml       # Microservices Orchestration
├── .env                     # Centralized Configuration
├── entrypoint.sh            # Automated Model Provisioning
├── backend/                 # Inference Service
│   ├── main.py              # API Logic
│   └── logic.py             # Business Logic & Model Loading
├── frontend/                # User Interface
│   └── app.py               # Dashboard
└── data/                    # Data Volume
```

---

## 📩 Contact
**Sail Ch**
*Senior AI/ML Engineer | Full-Stack ML Specialist*
