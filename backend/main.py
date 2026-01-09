from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import os
import random  # Placeholder for real model

app = FastAPI(title="Telecom Churn Analytics API")

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2")

class CustomerData(BaseModel):
    tenure: int
    monthly_charges: float
    total_charges: float
    contract_type: str
    internet_service: str

@app.get("/")
def health_check():
    return {"status": "Backend is running", "ollama_url": OLLAMA_BASE_URL}

@app.post("/predict")
def predict_churn(data: CustomerData):
    """
    Placeholder inference logic. 
    In real implementation: Load XGBoost model -> predict_proba()
    """
    # Mock logic: High charges + Low tenure = High Churn Risk
    risk_score = 0.0
    if data.monthly_charges > 80:
        risk_score += 0.4
    if data.tenure < 12:
        risk_score += 0.4
    
    churn_prob = min(risk_score + random.uniform(0, 0.1), 0.99)
    prediction = "Yes" if churn_prob > 0.5 else "No"
    
    # Mock SHAP reasoning
    reasons = []
    if data.monthly_charges > 80:
        reasons.append(f"High Monthly Charges (${data.monthly_charges})")
    if data.tenure < 12:
        reasons.append("Short Tenure (< 1 year)")

    return {
        "churn_prediction": prediction,
        "churn_probability": round(churn_prob, 2),
        "key_factors": reasons
    }

@app.post("/generate_email")
async def generate_email(data: CustomerData, churn_reason: str):
    """
    Calls Ollama to generate a retention email.
    """
    prompt = f"""
    You are a customer retention specialist for a Telecom company.
    Write a personalized email to a customer who is at risk of churning.
    
    Customer Context:
    - Tenure: {data.tenure} months
    - Contract: {data.contract_type}
    - Primary Churn Reason: {churn_reason}
    
    Goal: Offer them a discount or solution to stay. Keep it professional but warm.
    """
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{OLLAMA_BASE_URL}/api/generate",
                json={"model": LLM_MODEL, "prompt": prompt, "stream": False},
                timeout=60.0
            )
            if response.status_code == 200:
                return {"email": response.json().get("response", "Error parsing LLM response")}
            else:
                return {"email": f"Error from Ollama: {response.text}"}
    except Exception as e:
        return {"email": f"Failed to connect to LLM: {str(e)}"}
