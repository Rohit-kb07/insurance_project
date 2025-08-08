import streamlit as st
import pandas as pd
import joblib
from utils.file_upload import load_file

# Streamlit configuration
st.set_page_config(page_title="Insurance Fraud Detection", layout="wide")
st.title("🛡️ Insurance Fraud Detection & Policy Recommendation")

# Load the trained fraud model
model = joblib.load("fraud_model.pkl")

# Load policy recommendation data
policy_df = pd.read_csv("recommend.csv")  # Ensure this file exists in your directory

# Sidebar upload
st.sidebar.header("📄 Upload Insurance Claim File")
uploaded_file = st.sidebar.file_uploader("Upload CSV, Excel, or PDF", type=["csv", "xlsx", "pdf"])

# Input fields required by the model
input_data = {
    "Claim_Amount": 0.0,
    "Patient_Age": 0,
    "Deductible_Amount": 0.0,
    "CoPay_Amount": 0.0,
    "Number_of_Previous_Claims_Patient": 0,
    "Number_of_Previous_Claims_Provider": 0,
    "Provider_Patient_Distance_Miles": 0.0,
    "Length_of_Stay_Days": 0,
    "Number_of_Procedures": 0
}

# Handle uploaded file
if uploaded_file:
    data, filetype = load_file(uploaded_file)

    if filetype in ["csv", "excel"]:
        st.subheader("📊 Uploaded Table Preview")
        st.dataframe(data.head())
        st.session_state["uploaded_data"] = data
        st.session_state["data_type"] = filetype

    elif filetype == "pdf":
        st.subheader("📑 Extracted Fields from PDF")
        for key in input_data:
            if key in data:
                input_data[key] = data[key]
        st.json(data)
        st.session_state["uploaded_data"] = None
        st.session_state["data_type"] = "pdf"
else:
    st.info("Or manually enter the data below:")

# Manual inputs
st.subheader("📝 Enter Claim Details Manually")

input_data["Claim_Amount"] = st.number_input("Claim Amount", min_value=0.0, value=input_data["Claim_Amount"])
input_data["Patient_Age"] = st.number_input("Patient Age", min_value=0, value=input_data["Patient_Age"])
input_data["Deductible_Amount"] = st.number_input("Deductible Amount", min_value=0.0, value=input_data["Deductible_Amount"])
input_data["CoPay_Amount"] = st.number_input("CoPay Amount", min_value=0.0, value=input_data["CoPay_Amount"])
input_data["Number_of_Previous_Claims_Patient"] = st.number_input("Previous Claims by Patient", min_value=0, value=input_data["Number_of_Previous_Claims_Patient"])
input_data["Number_of_Previous_Claims_Provider"] = st.number_input("Previous Claims by Provider", min_value=0, value=input_data["Number_of_Previous_Claims_Provider"])
input_data["Provider_Patient_Distance_Miles"] = st.number_input("Distance (miles)", min_value=0.0, value=input_data["Provider_Patient_Distance_Miles"])
input_data["Length_of_Stay_Days"] = st.number_input("Length of Stay (Days)", min_value=0, value=input_data["Length_of_Stay_Days"])
input_data["Number_of_Procedures"] = st.number_input("Number of Procedures", min_value=0, value=input_data["Number_of_Procedures"])

# Analyze button
if st.button("🔍 Analyze"):
    st.subheader("📉 Fraud Detection Result")

    # Prepare input for model
    sample = pd.DataFrame([input_data])[model.feature_names_in_]
    fraud_prob = model.predict_proba(sample)[0][1]

    # Show fraud result
    if fraud_prob > 0.15:
        st.error(f"🚨 Fraud Likely Detected! (Probability: {fraud_prob:.2%})")
    else:
        st.success(f"✅ Claim Appears Legitimate (Probability: {fraud_prob:.2%})")

    # Policy Recommendation
    st.subheader("💡 Recommended Insurance Policies")

    age = input_data["Patient_Age"]
    claim_amt = input_data["Claim_Amount"]

    # Filter policies based on logic
    recommended = policy_df[
        (policy_df["min_age"] <= age) &
        (policy_df["max_age"] >= age) &
        (policy_df["min_coverage"] <= claim_amt)
    ].sort_values(by="premium")

    if not recommended.empty:
        st.success(f"✅ {len(recommended)} policy(ies) found.")

        for i, row in recommended.iterrows():
            with st.expander(f"🔎 {row['policy_name']} — ₹{row['premium']} Premium"):
                st.markdown(f"**Policy Name:** {row['policy_name']}")
                st.markdown(f"**Coverage Amount:** ₹{row['coverage_amount']}")
                st.markdown(f"**Premium:** ₹{row['premium']}")
                st.markdown(f"**Benefits:** {row['benefits']}")
                st.markdown(f"**Eligible Age Range:** {row['min_age']} - {row['max_age']}")
                st.markdown(f"**Minimum Required Coverage:** ₹{row['min_coverage']}")
    else:
        st.warning("⚠️ No matching policies found for your input details.")
