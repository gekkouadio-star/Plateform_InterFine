# test_workflow.py

from ai.document_analysis.pdf_extractor import extract_text
from ai.document_analysis.financial_parser import parse_financial_data
from ai.scoring_engine.credit_score import calculate_score

text = extract_text(
    "documents/uploads/bilan.pdf"
)

financials = parse_financial_data(text)

score = calculate_score(
    revenue=financials["revenue"],
    profit=financials["profit"],
    years_active=5,
    debt_ratio=0.25
)

print("Financials :", financials)
print("Score :", score)