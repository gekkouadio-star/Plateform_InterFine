from pydantic import BaseModel

class MatchingRequest(BaseModel):
    credit_score: int