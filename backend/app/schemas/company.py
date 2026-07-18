from pydantic import BaseModel

class CompanyCreate(BaseModel):
    company_name: str
    rccm: str
    sector: str
    city: str