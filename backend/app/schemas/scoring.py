from pydantic import BaseModel

class ScoringRequest(BaseModel):
    revenue: float
    profit: float
    years_active: int
    debt_ratio: float