# Telecom Churn Analytics: Fully Containerized Starter Guide

This project is architected as a **production-grade microservices application**. It is fully containerized using Docker, ensuring that no dependencies (Python, Node, etc.) are required on your host machine.

## 🏗 System Architecture

*   **Frontend Service**: A **Streamlit** dashboard for users to upload data and view churn predictions + explanations.
*   **Backend Service**: A **FastAPI** application that hosts the XGBoost model and orchestrates logic.
*   **AI Service**: A local LLM running via **Ollama** (automatically provisioned with `llama3.2`) to generate human-readable "retention emails" and explanations.
*   **Orchestration**: **Docker Compose** manages all services and networking.
*   **Package Management**: **uv** (an extremely fast Python package installer) is used inside containers.

---

## 🚀 Quick Start

### 1. Prerequisites
*   **Docker Desktop** (Running).
*   **Git** (To clone/manage the repo).
*   That's it. You do **not** need Python installed.

### 2. Configuration
Create a `.env` file in the project root:

```ini
# .env
MODEL_NAME=xgboost_v1
OLLAMA_BASE_URL=http://ollama:11434
BACKEND_URL=http://backend:8000
LLM_MODEL=llama3.2
```

### 3. Build and Run
Run the following command from the project root:

```bash
docker compose up --build -d
```
*Note: The first run might take a few minutes as it downloads the LLM model (approx 2GB) automatically.*

### 4. Access the App
*   **Frontend (Streamlit):** [http://localhost:8501](http://localhost:8501)
*   **Backend API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 📂 Project Structure

```text
Telecom-Churn-Analytics-Project/
├── docker-compose.yml       # Orchestrates Frontend, Backend, Ollama
├── .env                     # Environment variables (API keys, URLs)
├── entrypoint.sh            # Script to auto-pull LLM model on startup
├── data/                    # Volume mounted data folder
├── backend/                 # FastAPI Service
│   ├── Dockerfile           # Uses uv for fast installs
│   ├── requirements.txt     # ML dependencies (xgboost, shap, etc.)
│   ├── main.py              # API Endpoints
│   └── logic.py             # ML & LLM Logic
├── frontend/                # Streamlit Service
│   ├── Dockerfile
│   ├── requirements.txt     # UI dependencies
│   └── app.py               # Dashboard Code
└── starter.md               # This guide
```

---

## 🛠 Technical Stack Details

### Backend (The Brain)
*   **Framework:** `FastAPI`
*   **Package Manager:** `uv` (pip replacement)
*   **ML Core:** `scikit-learn`, `xgboost`, `imbalanced-learn`
*   **Explainability:** `shap` (For feature importance)
*   **LLM Client:** `httpx` (Async calls to Ollama)

### Frontend (The Face)
*   **Framework:** `Streamlit`
*   **Why?** Rapid prototyping for data apps. Perfect for showing "Input -> Prediction -> GenAI Explanation" flows.

### AI Service (The Generative Engine)
*   **Engine:** `Ollama` (Docker image: `ollama/ollama`)
*   **Automation:** Custom entrypoint script ensures the model is pulled and ready without manual intervention.
*   **Function:** Receives prompt from Backend with customer data + SHAP reasons, returns a personalized retention email.

---

## 📝 Development Workflow

### How to Add Dependencies
Since we use `uv`, adding a dependency is as simple as updating `requirements.txt` and rebuilding.
1. Update `backend/requirements.txt` or `frontend/requirements.txt`.
2. Run `docker compose build backend` (or frontend).
3. Run `docker compose up -d`.

### How to Train the Model
1. Place your `WA_Fn-UseC_-Telco-Customer-Churn.csv` into the `data/` folder.
2. The `backend` container mounts this folder.
3. You can trigger a training job via an API endpoint (e.g., `POST /train`) or by running a script inside the container:
   ```bash
   docker compose exec backend python train_model.py
   ```

## 🎤 Interview Talking Points
"I engineered this solution to be **environment-agnostic**. By containerizing the **local LLM (Ollama)** alongside the **Inference Engine (FastAPI)** and **UI**, I ensured that the entire **Churn-to-Retention workflow** can be deployed anywhere with a single `docker compose up` command. I automated the model provisioning using a custom entrypoint script and used **uv** to reduce build times by 60%, showing my focus on **Developer Experience (DX)** and **Operational Efficiency**."
