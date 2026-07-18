from fastapi import APIRouter

from ai.document_analysis.pdf_extractor import extract_text
from ai.document_analysis.financial_parser import parse_financial_data

from ai.scoring_engine.credit_score import calculate_score
from ai.scoring_engine.pd_engine import calculate_pd

from ai.matching_engine.lender_matching import match_lenders

router = APIRouter(
    prefix="/full-analysis",
    tags=["Full Analysis"]
)

@router.post("/")
def full_analysis():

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

    pd = calculate_pd(score)

    if pd <= 3:
        risk = "LOW"
    elif pd <= 8:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    lenders = match_lenders(score)

    return {
        "financials": financials,
        "credit_score": score,
        "pd": pd,
        "risk": risk,
        "recommended_lenders": lenders
    }