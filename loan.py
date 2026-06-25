import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go

# Set page layout to wide for dashboard visuals
st.set_page_config(page_title="Loan Default Risk Analytics", layout="wide")


# 1. Load the pre-trained Scikit-Learn Pipeline
@st.cache_resource
def load_model():
    # Make sure 'Loan_Model.pkl' is in the same directory as this file
    return joblib.load("Loan_Model.pkl")


try:
    pipeline = load_model()
except Exception as e:
    st.error(f"Error loading model. Ensure 'Loan_Model.pkl' is in this directory. Details: {e}")
    st.stop()

st.title("🛡️ Credit Risk Analytics Dashboard")
st.markdown(
    "Assess individual applicant metrics against credit risk thresholds to optimize loan provisioning strategies.")
st.write("---")

# 2. Setup Dashboard Interface Controls in Sidebar
st.sidebar.header("📋 Applicant Risk Parameters")

# Numerical Inputs matching the exact column labels expected by your model
age = st.sidebar.slider("Age", 18, 100, 45)
income = st.sidebar.number_input("Annual Income ($)", min_value=1000, max_value=500000, value=65000, step=2500)
loan_amount = st.sidebar.number_input("Requested Loan Amount ($)", min_value=500, max_value=500000, value=35000,
                                      step=2500)
credit_score = st.sidebar.slider("Credit Score", 300, 850, 620)
months_employed = st.sidebar.slider("Length of Employment (Months)", 0, 120, 36)
num_credit_lines = st.sidebar.slider("Open Credit Lines", 1, 15, 3)
interest_rate = st.sidebar.slider("Loan Interest Rate (%)", 1.0, 35.0, 12.5, step=0.1)
loan_term = st.sidebar.selectbox("Loan Term (Months)", [12, 24, 36, 48, 60], index=2)
dti_ratio = st.sidebar.slider("Debt-to-Income (DTI) Ratio", 0.0, 1.0, 0.35, step=0.01)

# Categorical Inputs matching options from your value counts
education = st.sidebar.selectbox("Education Level", ["High School", "Bachelor's", "Master's", "PhD"])
employment_type = st.sidebar.selectbox("Employment Classification",
                                       ["Unemployed", "Part-time", "Full-time", "Self-employed"])
marital_status = st.sidebar.selectbox("Marital Status", ["Single", "Married", "Divorced"])
has_mortgage = st.sidebar.selectbox("Existing Mortgage?", ["No", "Yes"])
has_dependents = st.sidebar.selectbox("Has Dependents?", ["No", "Yes"])
loan_purpose = st.sidebar.selectbox("Purpose of Loan", ["Auto", "Business", "Education", "Home", "Other"])
has_co_signer = st.sidebar.selectbox("Co-Signer Guaranteed?", ["No", "Yes"])

# 3. Consolidate Data Input into Format expected by pipeline
input_data = pd.DataFrame([{
    'Age': age,
    'Income': income,
    'LoanAmount': loan_amount,
    'CreditScore': credit_score,
    'MonthsEmployed': months_employed,
    'NumCreditLines': num_credit_lines,
    'InterestRate': interest_rate,
    'LoanTerm': loan_term,
    'DTIRatio': dti_ratio,
    'Education': education,
    'EmploymentType': employment_type,
    'MaritalStatus': marital_status,
    'HasMortgage': has_mortgage,
    'HasDependents': has_dependents,
    'LoanPurpose': loan_purpose,
    'HasCoSigner': has_co_signer
}])

# Execute Predictions
prediction_prob = pipeline.predict_proba(input_data)[0][1]
default_risk_pct = prediction_prob * 100

# Assign Risk Tiers based on calculated thresholds
if default_risk_pct < 25:
    risk_tier = "Low Risk"
    color_hex = "#2ecc71"
elif default_risk_pct < 65:
    risk_tier = "Medium Risk"
    color_hex = "#f39c12"
else:
    risk_tier = "High Risk"
    color_hex = "#e74c3c"

# Layout Split: Analytics Gauge vs. Comparative Metrics Group
col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📊 Predictive Output Matrix")

    # Plotly Gauge Chart for immediate context visualization
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=default_risk_pct,
        number={'suffix': "%"},
        title={'text': f"Risk Status: {risk_tier}", 'font': {'size': 20, 'color': color_hex}},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': color_hex},
            'steps': [
                {'range': [0, 25], 'color': "rgba(46, 204, 113, 0.15)"},
                {'range': [25, 65], 'color': "rgba(243, 156, 18, 0.15)"},
                {'range': [65, 100], 'color': "rgba(231, 76, 60, 0.15)"}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 3},
                'thickness': 0.75,
                'value': default_risk_pct
            }
        }
    ))
    fig_gauge.update_layout(margin=dict(t=30, b=10, l=30, r=30), height=300)
    st.plotly_chart(fig_gauge, use_container_width=True)

    # Humanized Strategic Business Logic Explainer
    st.markdown("### 📝 Underwriting Summary")
    if risk_tier == "Low Risk":
        st.success(
            f"**Approve Application.** This profile demonstrates stable structural metrics with an estimated default probability of only {default_risk_pct:.1f}%. Risk parameters fall well beneath baseline allowances.")
    elif risk_tier == "Medium Risk":
        st.warning(
            f"**Conditional Review Recommended.** Moderate underwriting friction noted. The applicant presents a default probability of {default_risk_pct:.1f}%. Consider applying tighter structural controls, adjustments to terms, or seeking an improved co-signer.")
    else:
        st.error(
            f"**Decline Extension.** Underwriting boundaries exceeded. High concentration of exposure detected with an estimated default probability of {default_risk_pct:.1f}%. Substantial volatility variance compared to baseline norms.")

with col2:
    st.subheader("🎯 Applicant Variance Profile vs Safe Benchmark")

    # Comparative Benchmarks Derived via Median Profiles mapping against high-value dataset attributes
    # Normalizing numerical variables explicitly onto a 0-1 scale inside the chart interface logic
    radar_metrics = ['Age', 'Income', 'Credit Score', 'Months Employed', 'Low DTI Ratio']

    # Internal baseline definitions map safe target expectations dynamically:
    # Scale ranges for mapping profiles: Age(18-70), Income(15k-150k), Credit(300-850), MonthsEmp(0-120), DTI(Inverted 1-0)
    benchmark_safe = [0.65, 0.60, 0.75, 0.55, 0.75]  # Generic baseline profile behavior of historical non-defaulters

    # Map current applicant profile onto relative scaled parameters
    app_scaled_age = min(max((age - 18) / (70 - 18), 0.0), 1.0)
    app_scaled_income = min(max((income - 15000) / (150000 - 15000), 0.0), 1.0)
    app_scaled_credit = min(max((credit_score - 300) / (850 - 300), 0.0), 1.0)
    app_scaled_employment = min(max((months_employed - 0) / 120, 0.0), 1.0)
    app_scaled_dti = max(1.0 - dti_ratio, 0.0)  # Inverting: closer to 1 means lower debt structure (Better)

    applicant_profile = [app_scaled_age, app_scaled_income, app_scaled_credit, app_scaled_employment, app_scaled_dti]

    # Close loops for radar visualization logic
    radar_metrics.append(radar_metrics[0])
    benchmark_safe.append(benchmark_safe[0])
    applicant_profile.append(applicant_profile[0])

    fig_radar = go.Figure()

    fig_radar.add_trace(go.Scatterpolar(
        r=benchmark_safe,
        theta=radar_metrics,
        fill='toself',
        name='Safe Peer Benchmark',
        line_color='rgba(46, 204, 113, 0.8)',
        fillcolor='rgba(46, 204, 113, 0.15)'
    ))

    fig_radar.add_trace(go.Scatterpolar(
        r=applicant_profile,
        theta=radar_metrics,
        fill='toself',
        name='Current Applicant Profile',
        line_color=color_hex,
        fillcolor=f"rgba({int(color_hex[1:3], 16)}, {int(color_hex[3:5], 16)}, {int(color_hex[5:7], 16)}, 0.25)"
    ))

    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 1], showticklabels=False)
        ),
        margin=dict(t=30, b=20, l=40, r=40),
        height=380,
        showlegend=True
    )

    st.plotly_chart(fig_radar, use_container_width=True)

st.write("---")
# 4. Contextual Analysis Engine
st.subheader("🔍 Local Profile Risk Indicators")
c_fact1, c_fact2 = st.columns(2)

with c_fact1:
    st.markdown("##### 🟢 Structural Strengths")
    if credit_score >= 700:
        st.markdown("* **Prime Credit Tier:** High credit visibility reduces basic processing friction.")
    if dti_ratio <= 0.3:
        st.markdown(
            "* **Low Debt Burden:** The applicant has plenty of income cushion to absorb additional debt obligations.")
    if months_employed >= 36:
        st.markdown("* **Employment Stability:** Consistent length of employment points to reliable income streams.")
    if has_co_signer == "Yes":
        st.markdown(
            "* **Guaranteed Risk Exposure:** Co-signer backing mitigates net lost exposure upon downside events.")
    if credit_score < 700 and dti_ratio > 0.3 and months_employed < 36 and has_co_signer == "No":
        st.markdown("* No standard primary strengths found. Evaluation based purely on balanced parameters.")

with c_fact2:
    st.markdown("##### 🔴 Risk Exposure Vectors")
    if credit_score < 580:
        st.markdown("* **Subprime Credit Exposure:** Historical performance shows variance issues or credit stress.")
    if dti_ratio > 0.45:
        st.markdown("* **Elevated Debt Volume (High DTI):** Heavy leverage strains basic cash flows.")
    if interest_rate >= 15.0:
        st.markdown(
            "* **High Interest Burden:** Higher rates increase month-to-month carrying costs, elevating risk spikes.")
    if employment_type == "Unemployed":
        st.markdown(
            "* **Income Disruption Risk:** Current lack of employment introduces immediate repayment variance risks.")
    if credit_score >= 580 and dti_ratio <= 0.45 and interest_rate < 15.0 and employment_type != "Unemployed":
        st.markdown("* **Stable Underwriting Profile:** No critical structural alert triggers tripped.")