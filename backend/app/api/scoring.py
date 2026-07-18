from fastapi import APIRouter

from backend.app.schemas.scoring import (
    ScoringRequest
)

from ai.scoring_engine.credit_score import (
    calculate_score
)

router = APIRouter(
    prefix="/scoring",
    tags=["Scoring"]
)

@router.post("/")
def scoring(data: ScoringRequest):

    score = calculate_score(
        revenue=data.revenue,
        profit=data.profit,
        years_active=data.years_active,
        debt_ratio=data.debt_ratio
    )

    if score >= 800:
        risk = "A"
    elif score >= 650:
        risk = "B"
    elif score >= 500:
        risk = "C"
    else:
        risk = "D"

    return {
        "credit_score": score,
        "risk_level": risk
    }