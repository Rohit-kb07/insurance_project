# pages/explainable_ai.py

import streamlit as st
import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt
from utils.file_upload import load_file

st.set_page_config(page_title="Explainable AI - Fraud Detection", layout="wide")
st.title("🧠 Explainable AI for Fraud Predictions")

# Load model
model = joblib.load("fraud_model.pkl")

# Sidebar upload
st.sidebar.header("📄 Upload Insurance Claim File")
uploaded_file = st.sidebar.file_uploader("Upload CSV, Excel, or PDF", type=["csv", "xlsx", "pdf"])

if uploaded_file:
    data, filetype = load_file(uploaded_file)

    if filetype in ["csv", "excel"]:
        st.subheader("📊 Uploaded Claims Data")
        st.dataframe(data.head())

        # Ensure only model features are used
        if all(f in data.columns for f in model.feature_names_in_):
            X = data[model.feature_names_in_]

            st.subheader("🔍 Generating SHAP Explanations...")
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(X)

            # Feature importance bar chart
            st.subheader("📌 Global Feature Importance")
            shap.summary_plot(shap_values, X, plot_type="bar", show=False)
            st.pyplot(plt.gcf())
            plt.clf()

            # Force plot for first prediction
            st.subheader("📍 First Claim Explanation")
            shap.initjs()
            fig = shap.force_plot(explainer.expected_value[1], shap_values[1][0, :], X.iloc[0, :], matplotlib=True, show=False)
            st.pyplot(fig)

        else:
            st.error("Uploaded file is missing required model features.")

    elif filetype == "pdf":
        st.warning("⚠️ XAI is only available for CSV/Excel files right now.")
else:
    st.info("Please upload a file to see explainable AI results.")
