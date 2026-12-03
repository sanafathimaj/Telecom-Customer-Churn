
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# Load model
model = joblib.load(
    r'C:\Users\sanaf\OneDrive\Desktop\PROJECTS\Telecom-Customer-Churn\models\churn_model.pkl'
)

# Title
st.title("📊 Telecom Customer Churn Prediction")
st.markdown(
    "Predict customer churn using a Machine Learning model."
)

st.divider()

# Sidebar
st.sidebar.header("Customer Information")

# Personal information
st.sidebar.subheader("Personal Details")

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
senior_citizen = st.sidebar.selectbox("Senior Citizen", [0, 1])
partner = st.sidebar.selectbox("Partner", ["Yes", "No"])
dependents = st.sidebar.selectbox("Dependents", ["Yes", "No"])

# Service information
st.sidebar.subheader("Services")

tenure = st.sidebar.number_input(
    "Tenure (months)", min_value=0, max_value=72, value=12
)

phone_service = st.sidebar.selectbox("Phone Service", ["Yes", "No"])

multiple_lines = st.sidebar.selectbox(
    "Multiple Lines", ["Yes", "No", "No phone service"]
)

internet_service = st.sidebar.selectbox(
    "Internet Service", ["DSL", "Fiber optic", "No"]
)

online_security = st.sidebar.selectbox(
    "Online Security", ["Yes", "No", "No internet service"]
)

online_backup = st.sidebar.selectbox(
    "Online Backup", ["Yes", "No", "No internet service"]
)

device_protection = st.sidebar.selectbox(
    "Device Protection", ["Yes", "No", "No internet service"]
)

tech_support = st.sidebar.selectbox(
    "Tech Support", ["Yes", "No", "No internet service"]
)

streaming_tv = st.sidebar.selectbox(
    "Streaming TV", ["Yes", "No", "No internet service"]
)

streaming_movies = st.sidebar.selectbox(
    "Streaming Movies", ["Yes", "No", "No internet service"]
)

# Billing information
st.sidebar.subheader("Billing Details")

contract = st.sidebar.selectbox(
    "Contract", ["Month-to-month", "One year", "Two year"]
)

paperless_billing = st.sidebar.selectbox(
    "Paperless Billing", ["Yes", "No"]
)

payment_method = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

monthly_charges = st.sidebar.number_input(
    "Monthly Charges", min_value=0.0, value=70.0
)

total_charges = st.sidebar.number_input(
    "Total Charges", min_value=0.0, value=840.0
)

# Main dashboard
st.subheader("Customer Churn Analysis")

st.info(
    "Enter customer details in the sidebar "
    "and click Predict Churn."
)

if st.button("Predict Churn", type="primary"):

    customer_data = pd.DataFrame({
        'gender': [gender],
        'SeniorCitizen': [senior_citizen],
        'Partner': [partner],
        'Dependents': [dependents],
        'tenure': [tenure],
        'PhoneService': [phone_service],
        'MultipleLines': [multiple_lines],
        'InternetService': [internet_service],
        'OnlineSecurity': [online_security],
        'OnlineBackup': [online_backup],
        'DeviceProtection': [device_protection],
        'TechSupport': [tech_support],
        'StreamingTV': [streaming_tv],
        'StreamingMovies': [streaming_movies],
        'Contract': [contract],
        'PaperlessBilling': [paperless_billing],
        'PaymentMethod': [payment_method],
        'MonthlyCharges': [monthly_charges],
        'TotalCharges': [total_charges]
    })

    probability = model.predict_proba(customer_data)[0][1]

    threshold = 0.4

    st.divider()
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col2:
        prediction = (
            "Likely to Churn"
            if probability >= threshold
            else "Likely to Stay"
        )

        st.metric("Prediction", prediction)

    st.progress(float(probability))

    if probability >= threshold:
        st.error("⚠️ This customer has a higher likelihood of churning.")
    else:
        st.success("✅ This customer has a lower likelihood of churning.")

    st.caption("Classification threshold: 0.40")
