# utils/pdf_report.py

import hashlib
# Patch md5 to ignore 'usedforsecurity' if passed (fix for ReportLab issue)
_old_md5 = hashlib.md5
def _patched_md5(*args, **kwargs):
    kwargs.pop("usedforsecurity", None)
    return _old_md5(*args, **kwargs)
hashlib.md5 = _patched_md5

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
import datetime
from pdfrw import PdfReader, PdfWriter, PageMerge


# --------------------
# Fraud Report Generator
# --------------------
def generate_pdf_report(filename, claim_data, fraud_prob, prediction, top_features):
    """
    Creates a professional fraud detection PDF report.
    """
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1 * inch, height - 1 * inch, "Insurance Fraud Detection Report")

    # Date
    c.setFont("Helvetica", 10)
    c.drawString(1 * inch, height - 1.2 * inch,
                 f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Prediction & Probability
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1 * inch, height - 1.6 * inch, f"Prediction: {prediction}")
    c.setFont("Helvetica", 12)
    c.drawString(1 * inch, height - 1.8 * inch, f"Fraud Probability: {fraud_prob:.2%}")

    # Claim Details
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1 * inch, height - 2.2 * inch, "Claim Details:")
    c.setFont("Helvetica", 10)
    y = height - 2.4 * inch
    for key, value in claim_data.items():
        c.drawString(1 * inch, y, f"{key}: {value}")
        y -= 0.2 * inch

    # Top Features
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1 * inch, y - 0.2 * inch, "Top Contributing Features:")
    y -= 0.4 * inch
    c.setFont("Helvetica", 10)
    for feature, importance in top_features:
        c.drawString(1 * inch, y, f"{feature}: {importance:.4f}")
        y -= 0.2 * inch

    c.save()


# --------------------
# PDF Form Filler (Overlay Text)
# --------------------
def fill_pdf_form(template_path, output_path, data_dict):
    """
    Writes the provided data onto a static PDF template and returns the filled file path.
    """
    overlay_path = "overlay.pdf"
    c = canvas.Canvas(overlay_path, pagesize=A4)
    c.setFont("Helvetica", 12)

    # Coordinates mapping for each field in the PDF form
    positions = {
    # Patient Information
    "Patient_Name":    (180, 720),  # next to "Patient Name:"
    "Policy_Number":   (180, 705),  # next to "Policy Number:"
    "Claim_Amount":    (180, 691),  # next to "Claim Amount:"
    "Diagnosis_Code":  (180, 676),  # next to "Diagnosis Code:"
    "Date_of_Claim":   (180, 662),  # next to "Date of Claim:"

    # Hospital & Doctor Info (lower section)
    "Hospital_Name":   (180, 604),  # next to "Hospital Name:"
    "Doctor_Name":     (180, 590),  # next to "Doctor Name:"
    "Treatment_Type":  (180, 576),  # next to "Treatment Type:"

    # Fraud result (bottom)
    "Is_Fraudulent":   (180, 518), 
}

    # Write only fields that have positions mapped
    for field, value in data_dict.items():
        if field in positions:
            x, y = positions[field]
            c.drawString(x, y, str(value))

    c.save()

    # Merge overlay with the original template
    template_pdf = PdfReader(template_path)
    overlay_pdf = PdfReader(overlay_path)

    for page in template_pdf.pages:
        merger = PageMerge(page)
        merger.add(overlay_pdf.pages[0]).render()

    PdfWriter(output_path, trailer=template_pdf).write()
    return output_path
