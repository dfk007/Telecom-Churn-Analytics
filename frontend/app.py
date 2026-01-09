import streamlit as st
import requests
import os

# Env var handling
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")

st.set_page_config(page_title="Telco Churn Analytics", layout="wide")

st.title("📊 Telecom Customer Churn Analytics")
st.markdown("Predict churn risk and generate AI-powered retention strategies.")

# Sidebar for Input
with st.sidebar:
    st.header("Customer Profile")
    tenure = st.slider("Tenure (Months)", 0, 72, 12)
    monthly_charges = st.number_input("Monthly Charges ($)", 0.0, 150.0, 70.0)
    total_charges = st.number_input("Total Charges ($)", 0.0, 10000.0, 840.0)
    contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    
    predict_btn = st.button("Predict Churn Risk")

# Main Dashboard Area
col1, col2 = st.columns(2)

if predict_btn:
    payload = {
        "tenure": tenure,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "contract_type": contract,
        "internet_service": internet
    }
    
    try:
        # 1. Get Prediction from Backend
        response = requests.post(f"{BACKEND_URL}/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            churn_prob = result['churn_probability']
            is_churn = result['churn_prediction'] == "Yes"
            
            with col1:
                st.subheader("Prediction Result")
                if is_churn:
                    st.error(f"⚠️ High Churn Risk ({churn_prob*100}%)")
                else:
                    st.success(f"✅ Low Churn Risk ({churn_prob*100}%)")
                
                st.write("**Key Risk Factors (SHAP):**")
                for factor in result['key_factors']:
                    st.write(f"- {factor}")

            # 2. GenAI Action
            with col2:
                st.subheader("AI Retention Strategy")
                if is_churn:
                    with st.spinner("Generating retention email via Llama 3..."):
                        # Send request to generate email
                        email_res = requests.post(
                            f"{BACKEND_URL}/generate_email", 
                            json={"data": payload, "churn_reason": ", ".join(result['key_factors'])}
                        )
                        if email_res.status_code == 200:
                            st.info("📧 Draft Email to Customer:")
                            st.text_area("Content", email_res.json().get("email"), height=300)
                        else:
                            st.error("Failed to generate email.")
                else:
                    st.info("Customer is happy. No immediate action needed.")

        else:
            st.error(f"Error from backend: {response.text}")
            
    except requests.exceptions.ConnectionError:
        st.error("🚨 Could not connect to Backend. Is Docker running?")
