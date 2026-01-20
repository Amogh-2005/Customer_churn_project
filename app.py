import streamlit as st
import pickle
import pandas as pd
import os

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("📉 Customer Churn Risk Prediction")
st.markdown(
    "Predict customer churn risk based on service usage, contract details, and support features."
)
st.divider()

MODEL_PATH = os.path.join("model", "churn_model.pkl")

with open(MODEL_PATH, "rb") as file: #opening the model file and getting the model and features 
    model_data = pickle.load(file)

model = model_data["model"]
features = model_data["features"]


#getting customer details
st.subheader("👤 Customer Information")

tenure = st.slider("Tenure (months)", 0, 72, 12)
monthly_charges = st.slider("Monthly Charges ($)", 20, 120, 70)

st.subheader("📄 Contract & Billing")

col1, col2 = st.columns(2)

with col1:
    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month", "One year", "Two year"]
    )

with col2:
    payment_method = st.selectbox(
        "Payment Method",
        ["Electronic check", "Mailed check", "Bank transfer", "Credit card"]
    )


st.subheader("🛠 Services")

col3, col4,col5,col6 = st.columns(4)

with col3:
    online_security = st.radio(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )

with col4:
    tech_support = st.radio(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )

with col5:
    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

with col6:
    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )


# Create empty input with all features set to 0
input_data = pd.DataFrame(0, index=[0], columns=features)

#assigning values to the features of input_data
input_data["tenure"] = tenure
input_data["MonthlyCharges"] = monthly_charges

if contract == "One year":
    input_data["Contract_One year"] = 1
elif contract == "Two year":
    input_data["Contract_Two year"] = 1
# Month-to-month → both remain 0

if online_security == "Yes":
    input_data["OnlineSecurity_Yes"] = 1
elif online_security == "No internet service":
    input_data["OnlineSecurity_No internet service"] = 1
# "No" → both remain 0

if tech_support == "Yes":
    input_data["TechSupport_Yes"] = 1
elif tech_support == "No internet service":
    input_data["TechSupport_No internet service"] = 1
# "No" → both remain 0

if internet_service == "Fiber optic":
    input_data["InternetService_Fiber optic"] = 1
elif internet_service == "No":
    input_data["InternetService_No"] = 1
# DSL → baseline (all zeros)

if payment_method != "Bank transfer (automatic)":
    col_name = f"PaymentMethod_{payment_method}"
    if col_name in input_data.columns:
        input_data[col_name] = 1

if paperless_billing == "Yes":
    input_data["PaperlessBilling_Yes"] = 1


st.divider()
if st.button("🔍 Predict Churn Risk"):
    churn_probability = model.predict_proba(input_data)[0][1]

    #THRESHOLD is taken as 0.37 for churn

    if churn_probability <= 0.25:
        risk = "Low Risk"
    elif churn_probability < 0.37:
        risk = "Medium Risk"
    else:
        risk = "High Risk"

    st.subheader("🚦 Churn Risk Level")

    if risk == "High Risk":
        st.markdown(
            "<div style='padding:20px; background-color:#ffcccc; border-radius:10px;'>"
            "<h2 style='color:#b30000;'>🔴 HIGH RISK</h2>"
            "<p>This customer is very likely to churn. Immediate retention action recommended.</p>"
            "</div>",
            unsafe_allow_html=True
        )

    elif risk == "Medium Risk":
        st.markdown(
            "<div style='padding:20px; background-color:#fff3cd; border-radius:10px;'>"
            "<h2 style='color:#856404;'>🟡 MEDIUM RISK</h2>"
            "<p>This customer shows churn tendencies. Monitor and engage proactively.</p>"
            "</div>",
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            "<div style='padding:20px; background-color:#d4edda; border-radius:10px;'>"
            "<h2 style='color:#155724;'>🟢 LOW RISK</h2>"
            "<p>This customer is likely to stay. No immediate action needed.</p>"
            "</div>",
            unsafe_allow_html=True
        )

    st.markdown(f"**Churn Probability:** `{churn_probability:.2%}`")
    st.progress(int(churn_probability * 100)) #creates a progress bar for probability

    st.divider()

    st.subheader("🎯 Recommended Actions")

    if risk == "High Risk":
        st.markdown(
            """
            <div style='padding:15px; background-color:#fff0f0; border-left:5px solid #ff6b6b; border-radius:5px;'>
                <strong>🔥 Immediate Intervention Required</strong><br>
                • Offer personalized discount or loyalty bonus<br>
                • Proactive call from retention team<br>
                • Highlight exclusive "loyal customer" benefits
            </div>
            """,
            unsafe_allow_html=True
        )

    elif risk == "Medium Risk":
        st.markdown(
            """
            <div style='padding:15px; background-color:#fff9e6; border-left:5px solid #ffc107; border-radius:5px;'>
                <strong>⚠️ Monitor & Engage</strong><br>
                • Send "we value your business" campaign<br>
                • Offer service upgrade or bundle discount<br>
                • Gather feedback through short survey
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            """
            <div style='padding:15px; background-color:#e6fff0; border-left:5px solid #28a745; border-radius:5px;'>
                <strong>✅ Maintain Engagement</strong><br>
                • Continue regular service updates<br>
                • Offer value-added content or tips<br>
                • Solicit feedback for service improvement
            </div>
            """,
            unsafe_allow_html=True
        )
