from fastapi import FastAPI

from backend.app.database.db import engine
from backend.app.database.base import Base

# Import des modèles
from backend.app.models.user import User
from backend.app.models.company import Company
from backend.app.models.funding_request import FundingRequest
from backend.app.models.document import Document

# Import des routes
from backend.app.api.auth import router as auth_router
from backend.app.api.companies import router as company_router
from backend.app.api.funding_requests import router as funding_router
from backend.app.api.scoring import router as scoring_router
from backend.app.api.matching import router as matching_router
from backend.app.api.documents import router as documents_router
from backend.app.api.document_analysis import router as document_analysis_router
from backend.app.api.auto_scoring import router as auto_scoring_router
from backend.app.api.risk import router as risk_router
from backend.app.api.full_analysis import router as full_analysis_router
from backend.app.api.fraud_detection import router as fraud_router
from backend.app.api.risk_report import router as risk_report_router

# Création de l'application
app = FastAPI(
    title="InterFine AI",
    description="Plateforme intelligente d'intermédiation financière pour les PME de l'UEMOA",
    version="2.0.0",
    contact={
        "name": "InterFine AI",
        "email": "contact@interfine.ai"
    }
)

# Création automatique des tables
Base.metadata.create_all(bind=engine)

# Enregistrement des routes API
app.include_router(auth_router, prefix="/api/v1")
app.include_router(company_router, prefix="/api/v1")
app.include_router(funding_router, prefix="/api/v1")
app.include_router(scoring_router, prefix="/api/v1")
app.include_router(matching_router, prefix="/api/v1")
app.include_router(documents_router, prefix="/api/v1")
app.include_router(document_analysis_router, prefix="/api/v1")
app.include_router(auto_scoring_router, prefix="/api/v1")
app.include_router(risk_router, prefix="/api/v1")
app.include_router(full_analysis_router, prefix="/api/v1")
app.include_router(fraud_router, prefix="/api/v1")
app.include_router(risk_report_router, prefix="/api/v1")

# Route racine
@app.get("/")
def root():
    return {
        "platform": "InterFine AI",
        "version": "2.0.0",
        "status": "running",
        "description": "Plateforme intelligente d'intermédiation financière"
    }

# Health Check
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "InterFine AI",
        "version": "2.0.0"
    }

# Informations API
@app.get("/about")
def about():
    return {
        "name": "InterFine AI",
        "mission": "Faciliter l'accès au financement des PME",
        "region": "UEMOA",
        "version": "2.0.0",
        "modules": [
            "Authentication",
            "Companies",
            "Funding Requests",
            "Documents",
            "Document Analysis",
            "Scoring",
            "Auto Scoring",
            "Risk Analysis",
            "Fraud Detection",
            "Matching",
            "Full Analysis",
            "Risk Report"
        ]
    }