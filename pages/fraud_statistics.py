import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Fraud Statistics", layout="wide")
st.title("📊 Fraud Data Statistics")

# Check if data is in session
if "uploaded_data" not in st.session_state or st.session_state["uploaded_data"] is None:
    st.error("⚠️ Please upload a dataset first from the Home page.")
    st.stop()

# Load data
data = st.session_state["uploaded_data"]

# Check required column
if "is_fraud" not in data.columns and "Is_Fraudulent" not in data.columns:
    st.error("Dataset must contain either 'is_fraud' or 'Is_Fraudulent' column.")
    st.stop()

# Normalize column name
if "Is_Fraudulent" in data.columns:
    data.rename(columns={"Is_Fraudulent": "is_fraud"}, inplace=True)

# Count fraud vs non-fraud
fraud_counts = data["is_fraud"].value_counts()

# Bar Chart
st.subheader("📌 Fraud vs Legitimate Claims (Bar Chart)")
fig1, ax1 = plt.subplots()
fraud_counts.plot(kind="bar", color=["green", "red"], ax=ax1)
ax1.set_xticklabels(["Legit", "Fraud"], rotation=0)
ax1.set_ylabel("Number of Claims")
st.pyplot(fig1)

st.markdown(f"""
- **Legitimate claims**: {fraud_counts.get(0, 0)}
- **Fraudulent claims**: {fraud_counts.get(1, 0)}
- Fraudulent claims account for **{round((fraud_counts.get(1,0) / len(data))*100, 2)}%** of all claims.

The bar chart clearly shows the comparison between the two categories.
""")

# Pie Chart
st.subheader("📌 Fraud Distribution (Pie Chart)")
fig2, ax2 = plt.subplots()
fraud_counts.plot.pie(autopct='%1.1f%%', labels=["Legit", "Fraud"], colors=["lightgreen", "salmon"], ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

st.markdown("""
The pie chart gives a **quick overview of fraud share** in your uploaded data.
This helps visualize how big a problem fraud is within the total number of claims.
""")

# Detailed counts
st.subheader("🔢 Raw Counts")
st.write(data["is_fraud"].value_counts().rename(index={0: "Legit", 1: "Fraud"}))

# Optional: Fraud by Age Group
if "Patient_Age" in data.columns:
    st.subheader("📈 Fraud Cases by Age Group")
    data["Age_Group"] = pd.cut(data["Patient_Age"], bins=[0, 25, 40, 60, 100], labels=["<25", "25–40", "40–60", "60+"])
    fraud_by_age = data[data["is_fraud"] == 1]["Age_Group"].value_counts().sort_index()

    fig3, ax3 = plt.subplots()
    fraud_by_age.plot(kind="bar", color="orange", ax=ax3)
    ax3.set_ylabel("Number of Fraud Cases")
    ax3.set_xlabel("Age Group")
    st.pyplot(fig3)

    st.markdown("""
This chart shows which **age groups** are more involved in fraudulent claims.
It can help in **targeted fraud detection or prevention strategies**.
""")
