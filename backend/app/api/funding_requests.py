from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.db import get_db
from backend.app.models.funding_request import FundingRequest
from backend.app.schemas.funding_request import FundingRequestCreate

router = APIRouter(
    prefix="/funding-requests",
    tags=["Funding Requests"]
)

@router.post("/")
def create_request(
    request: FundingRequestCreate,
    db: Session = Depends(get_db)
):
    db_request = FundingRequest(
        company_id=request.company_id,
        amount=request.amount,
        duration_months=request.duration_months,
        purpose=request.purpose
    )

    db.add(db_request)
    db.commit()
    db.refresh(db_request)

    return db_request


@router.get("/")
def get_requests(
    db: Session = Depends(get_db)
):
    return db.query(FundingRequest).all()