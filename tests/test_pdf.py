# test_pdf.py

from ai.document_analysis.pdf_extractor import extract_text

text = extract_text(
    "documents/uploads/bilan.pdf"
)

print(text[:2000])