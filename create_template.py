from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import hashlib

# Patch md5 to ignore unsupported argument in older OpenSSL
if "usedforsecurity" not in hashlib.md5.__code__.co_varnames:
    _md5_old = hashlib.md5
    hashlib.md5 = lambda data=b'': _md5_old(data)


def create_template():
    c = canvas.Canvas("form_template.pdf", pagesize=A4)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 800, "INSURANCE CLAIM FORM")
    
    c.setFont("Helvetica", 12)
    fields = [
        "Policy Number",
        "Claim ID",
        "Patient Name",
        "Patient Age",
        "Patient Gender",
        "Hospital Name",
        "Admission Date",
        "Discharge Date",
        "Diagnosis",
        "Procedure",
        "Claim Amount",
        "CoPay Amount",
        "Provider Type",
        "Provider Specialty",
        "Patient City",
        "Patient State",
        "Length of Stay (Days)",
        "Number of Procedures"
    ]
    
    y = 760
    for field in fields:
        c.drawString(50, y, f"{field}: ___________________________")
        y -= 25
    
    c.showPage()
    c.save()

if __name__ == "__main__":
    create_template()
