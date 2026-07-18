from sqlalchemy import Column, Integer, String, Float

from backend.app.database.base import Base

class FundingRequest(Base):
    __tablename__ = "funding_requests"

    id = Column(Integer, primary_key=True, index=True)

    company_id = Column(Integer)

    amount = Column(Float)

    duration_months = Column(Integer)

    purpose = Column(String)

    status = Column(String, default="PENDING")