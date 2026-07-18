from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.db import get_db

from backend.app.models.user import User

from backend.app.schemas.user import (
    UserCreate,
    UserLogin
)

from backend.app.core.security import (
    hash_password,
    verify_password
)

from backend.app.core.jwt import (
    create_access_token
)

from backend.app.core.dependencies import (
    get_current_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if existing_user:
        return {
            "error": "Cet utilisateur existe déjà"
        }

    db_user = User(
        email=user.email,
        hashed_password=hash_password(
            user.password
        ),
        role=user.role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {
        "message": "Compte créé avec succès",
        "user_id": db_user.id,
        "email": db_user.email,
        "role": db_user.role
    }


@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if not db_user:
        return {
            "error": "Utilisateur introuvable"
        }

    if not verify_password(
        user.password,
        db_user.hashed_password
    ):
        return {
            "error": "Mot de passe incorrect"
        }

    token = create_access_token(
        {
            "sub": db_user.email,
            "role": db_user.role,
            "user_id": db_user.id
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "email": db_user.email,
        "role": db_user.role
    }


@router.get("/me")
def me(
    current_user=Depends(get_current_user)
):
    return {
        "message": "Utilisateur authentifié",
        "user": current_user
    }