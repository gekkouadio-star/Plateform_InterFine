# test_financials.py

from ai.document_analysis.pdf_extractor import extract_text
from ai.document_analysis.financial_parser import parse_financial_data

text = extract_text(
    "documents/uploads/bilan.pdf"
)

financials = parse_financial_data(text)

print(financials)