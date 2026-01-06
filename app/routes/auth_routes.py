from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user_schema import SignupSchema, LoginSchema
from app.services.user_service import create_user, authenticate_user
from app.dependencies import get_db
from app.core.security import create_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(data: SignupSchema, db: Session = Depends(get_db)):
    user = create_user(db, data.email, data.password, data.role)
    return {"message": "Signup successful"}

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = authenticate_user(db, data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token(user.email, user.role)
    return {"access_token": token}
