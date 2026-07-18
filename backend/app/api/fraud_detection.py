from fastapi import APIRouter
from pydantic import BaseModel

from ai.fraud_detection.fraud_detector import detect_fraud

router = APIRouter(
    prefix="/fraud-detection",
    tags=["Fraud Detection"]
)

class FraudRequest(BaseModel):
    revenue: float
    bank_flow: float

@router.post("/")
def fraud_analysis(data: FraudRequest):

    fraud = detect_fraud(
        revenue=data.revenue,
        bank_flow=data.bank_flow
    )

    return {
        "fraud_alert": fraud
    }