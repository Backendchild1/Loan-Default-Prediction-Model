#importing model
import streamlit as st
import joblib
model = joblib.load("Loan_Model.pkl")



# --- Inputs ---
Age = st.sidebar.slider("Age", 0, 90, 8)
Income = st.sidebar.number_input("Income (#)", value = 50000.0)
senior_citizen = st.sidebar.selectbox("Are you a Senior Citizen(0-No and 1-Yes", [0, 1])
partner = st.sidebar.selectbox("Do you have a Partner", ["Yes", "No"])
dependents = st.sidebar.selectbox("Do you have Dependents", ["Yes", "No"])
phone_service = st.sidebar.selectbox("Do you have a Phone Service", ["Yes", "No"])
multiple_lines = st.sidebar.selectbox("Do you have Multiple Lines", ["No", "Yes"])
internet_service = st.sidebar.selectbox("Do you have an external internet service", ["DSL", "Fiber optic", "No"])
online_security = st.sidebar.selectbox("Online Security", ["No", "Yes", "No internet service"])
online_backup = st.sidebar.selectbox("Online Backup", ["No", "Yes", "No internet service"])
device_protection = st.sidebar.selectbox("Device Protection", ["No", "Yes", "No internet service"])
tech_support = st.sidebar.selectbox("Tech Support", ["No", "Yes", "No internet service"])
streaming_tv = st.sidebar.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
streaming_movies = st.sidebar.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])
contract = st.sidebar.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
paperless_billing = st.sidebar.selectbox("Paperless Billing", ["Yes", "No"])
payment_method = st.sidebar.selectbox("Payment Method", [
    "Electronic check", "Mailed check",
    "Bank transfer (automatic)", "Credit card (automatic)"
])

tenure = st.sidebar.slider("Tenure (Months)", 0, 72, 12)
monthly_charges = st.sidebar.number_input("Monthly Charges ($)", value=50.0)
total_charges = st.sidebar.number_input("Total Charges ($)", value=100.0)
