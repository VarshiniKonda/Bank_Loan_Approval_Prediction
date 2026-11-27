
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Bank Loan Approval Prediction",
    page_icon="🏦",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #f5f9f8;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #115e59, #0f766e);
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 10px;
}

.hero p {
    color: #d1fae5;
    font-size: 16px;
}

.section-title {
    color: #134e4a;
    font-size: 23px;
    font-weight: 700;
    margin-top: 15px;
}

div.stButton > button {
    background: #0f766e;
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-size: 16px;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #115e59;
    color: white;
    border: none;
}

.summary-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dcebe7;
    text-align: center;
}

.summary-label {
    color: #64748b;
    font-size: 14px;
}

.summary-value {
    color: #115e59;
    font-size: 25px;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px 5px 5px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
model_path = Path(__file__).parent / "models" / "bank_loan_model.pkl"

try:
    model = joblib.load(model_path)
except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>🏦 Bank Loan Approval Prediction</h1>
    <p>Smart insights powered by Machine Learning</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
Welcome! Enter the applicant details below to get a
machine learning-based prediction of loan approval status.
""")

st.markdown(
    '<div class="section-title">📋 Applicant Information</div>',
    unsafe_allow_html=True
)

# ---------------- APPLICATION FORM ----------------
with st.form("loan_application"):

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Personal Details")

        gender = st.selectbox("Gender", ["Male", "Female"])
        married = st.selectbox("Married", ["Yes", "No"])
        dependents = st.selectbox(
            "Number of Dependents", ["0", "1", "2", "3+"]
        )
        education = st.selectbox(
            "Education", ["Graduate", "Not Graduate"]
        )
        self_employed = st.selectbox(
            "Self Employed", ["Yes", "No"]
        )

    with col2:
        st.subheader("Financial Details")

        applicant_income = st.number_input(
            "Applicant Income", min_value=0, value=5000
        )
        coapplicant_income = st.number_input(
            "Coapplicant Income", min_value=0, value=0
        )
        loan_amount = st.number_input(
            "Loan Amount (in thousands)", min_value=0, value=150
        )
        loan_term = st.selectbox(
            "Loan Term (months)", [360, 180, 120, 84, 60, 36, 12]
        )
        credit_history = st.selectbox(
            "Credit History",
            [1.0, 0.0],
            format_func=lambda x:
                "Good (1)" if x == 1.0 else "Poor (0)"
        )
        property_area = st.selectbox(
            "Property Area", ["Urban", "Semiurban", "Rural"]
        )

    submitted = st.form_submit_button(
        "🔍 Predict Loan Status",
        use_container_width=True
    )

# ---------------- PREDICTION ----------------
if submitted:

    input_data = pd.DataFrame([{
        "Gender": gender,
        "Married": married,
        "Dependents": dependents,
        "Education": education,
        "Self_Employed": self_employed,
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Property_Area": property_area
    }])

    try:
        prediction = model.predict(input_data)[0]

        st.markdown("---")
        st.markdown(
            '<div class="section-title">📊 Prediction Result</div>',
            unsafe_allow_html=True
        )

        if prediction == 1:
            st.success("✅ Loan Approved (Predicted)")
        else:
            st.error("❌ Loan Not Approved (Predicted)")

    except Exception as e:
        st.error(f"Prediction failed: {e}")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Bank Loan Approval Prediction | Machine Learning Project<br>
    Educational purposes only. This is not an actual bank lending decision.
</div>
""", unsafe_allow_html=True)
