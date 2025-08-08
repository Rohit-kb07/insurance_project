# utils/file_upload.py

import pandas as pd
import fitz  # PyMuPDF
import re

def load_file(uploaded_file):
    """Load and parse uploaded file (CSV, Excel, or PDF)."""
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        return df, "csv"
    
    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)
        return df, "excel"
    
    elif uploaded_file.name.endswith(".pdf"):
        text = extract_text_from_pdf(uploaded_file)
        parsed_data = extract_fields_from_text(text)
        return parsed_data, "pdf"
    
    else:
        return None, "unsupported"

def extract_text_from_pdf(uploaded_file):
    """Extract text from uploaded PDF using PyMuPDF."""
    text = ""
    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text()
    return text

def extract_fields_from_text(text):
    """Extract relevant insurance fields from PDF text."""
    def _extract(pattern):
        match = re.search(pattern, text)
        return float(match.group(1)) if match else 0.0

    def _extract_int(pattern):
        match = re.search(pattern, text)
        return int(match.group(1)) if match else 0

    return {
        "Claim_Amount": _extract(r"Claim Amount:\s*([\d.]+)"),
        "Patient_Age": _extract_int(r"Patient Age:\s*(\d+)"),
        "Deductible_Amount": _extract(r"Deductible:\s*([\d.]+)"),
        "CoPay_Amount": _extract(r"CoPay:\s*([\d.]+)"),
        "Number_of_Previous_Claims_Patient": _extract_int(r"Previous Claims \(Patient\):\s*(\d+)"),
        "Number_of_Previous_Claims_Provider": _extract_int(r"Previous Claims \(Provider\):\s*(\d+)"),
        "Provider_Patient_Distance_Miles": _extract(r"Provider-Patient Distance:\s*([\d.]+)")
    }
