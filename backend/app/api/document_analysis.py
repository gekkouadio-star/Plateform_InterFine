from fastapi import APIRouter

from ai.document_analysis.pdf_extractor import (
    extract_text
)

from ai.document_analysis.financial_parser import (
    parse_financial_data
)

router = APIRouter(
    prefix="/document-analysis",
    tags=["Document Analysis"]
)

@router.post("/financial-analysis")
def financial_analysis():

    text = extract_text(
        "documents/uploads/bilan.pdf"
    )

    data = parse_financial_data(text)

    return data