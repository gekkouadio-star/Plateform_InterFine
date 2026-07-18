from pydantic import BaseModel

class FundingRequestCreate(BaseModel):
    company_id: int
    amount: float
    duration_months: int
    purpose: str