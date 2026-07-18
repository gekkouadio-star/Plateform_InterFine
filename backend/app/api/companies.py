from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.db import get_db
from backend.app.models.company import Company
from backend.app.schemas.company import CompanyCreate

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

@router.post("/")
def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db)
):
    db_company = Company(
        company_name=company.company_name,
        rccm=company.rccm,
        sector=company.sector,
        city=company.city
    )

    db.add(db_company)
    db.commit()
    db.refresh(db_company)

    return db_company


@router.get("/")
def get_companies(
    db: Session = Depends(get_db)
):
    return db.query(Company).all()