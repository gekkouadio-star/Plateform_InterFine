from fastapi import APIRouter, HTTPException

from ai.document_analysis.pdf_extractor import extract_text
from ai.document_analysis.financial_parser import parse_financial_data
from ai.scoring_engine.credit_score import calculate_score

router = APIRouter(
    prefix="/auto-scoring",
    tags=["Auto Scoring"]
)

@router.post("/")
def auto_scoring():

    pdf_path = "documents/uploads/bilan.pdf"

    try:
        text = extract_text(pdf_path)

    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=f"Impossible de lire le fichier : {e}"
        )

    financials = parse_financial_data(text)

    score = calculate_score(
        revenue=financials["revenue"],
        profit=financials["profit"],
        years_active=5,
        debt_ratio=0.25
    )

    if score >= 800:
        risk_level = "A"
    elif score >= 650:
        risk_level = "B"
    elif score >= 500:
        risk_level = "C"
    else:
        risk_level = "D"

    return {
        "financials": financials,
        "credit_score": score,
        "risk_level": risk_level
    }