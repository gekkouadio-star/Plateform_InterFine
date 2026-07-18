from fastapi import APIRouter
from pydantic import BaseModel

from ai.scoring_engine.pd_engine import calculate_pd


class RiskRequest(BaseModel):
    credit_score: int


router = APIRouter(
    prefix="/risk",
    tags=["Risk"]
)


@router.post("/")
def risk_analysis(data: RiskRequest):

    pd = calculate_pd(data.credit_score)

    if pd <= 3:
        risk = "LOW"
    elif pd <= 8:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    return {
        "credit_score": data.credit_score,
        "pd": pd,
        "risk": risk
    }