from fastapi import APIRouter

router = APIRouter(
    prefix="/risk-report",
    tags=["Risk Report"]
)

@router.get("/")
def get_report():

    return {
        "company": "KGK Agro",
        "credit_score": 645,
        "pd": 9.5,
        "risk": "HIGH",
        "recommended_lenders": [
            "BOA",
            "Coris Bank",
            "Cofina"
        ]
    }