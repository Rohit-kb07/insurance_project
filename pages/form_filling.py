# pages/form_filling.py

import streamlit as st
from utils.pdf_report import fill_pdf_form
import os

st.set_page_config(page_title="Form Filling", layout="wide")
st.title("📝 Automated Claim Form Filling")

# User inputs
st.subheader("Enter Claim Details to Fill Form")

form_data = {
    "Patient_Name": st.text_input("Patient Name"),
    "Policy_Number": st.text_input("Policy Number"),
    "Claim_Amount": st.number_input("Claim Amount (₹)", min_value=0.0),
    "Diagnosis_Code": st.text_input("Diagnosis Code"),
    "Date_of_Claim": st.date_input("Date of Claim").strftime("%Y-%m-%d"),
    "Hospital_Name": st.text_input("Hospital Name"),
    "Doctor_Name": st.text_input("Doctor Name"),
    "Treatment_Type": st.text_input("Treatment Type"),
    "Is_Fraudulent": st.selectbox("Is Fraudulent?", ["No", "Yes"])
}

if st.button("📄 Fill & Download Form"):
    template_path = "form_template.pdf"
    output_path = "filled_claim_form.pdf"

    if not os.path.exists(template_path):
        st.error("❌ Template PDF not found! Please add form_template.pdf to the root directory.")
    else:
        filled_pdf = fill_pdf_form(template_path, output_path, form_data)

        with open(filled_pdf, "rb") as f:
            st.download_button(
                label="⬇️ Download Filled Form",
                data=f,
                file_name="filled_claim_form.pdf",
                mime="application/pdf"
            )
