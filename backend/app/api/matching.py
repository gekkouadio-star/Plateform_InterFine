from fastapi import APIRouter

from backend.app.schemas.matching import MatchingRequest

from ai.matching_engine.lender_matching import (
    match_lenders
)

router = APIRouter(
    prefix="/matching",
    tags=["Matching"]
)

@router.post("/")
def matching(data: MatchingRequest):

    lenders = match_lenders(
        data.credit_score
    )

    return {
        "credit_score": data.credit_score,
        "recommended_lenders": lenders
    }