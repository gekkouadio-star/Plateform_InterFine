from sqlalchemy import Column, Integer, String
from backend.app.database.base import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String)
    rccm = Column(String)
    sector = Column(String)
    city = Column(String)