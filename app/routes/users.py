from sqlalchemy.orm import Session
from app.database import *
from app.models import *
from app.schemas import *
from app.utils.jwt_handler import *
from app import models
from fastapi import APIRouter, HTTPException, Depends, status



router = APIRouter()

@router.post("/login", response_model=Token)
def login(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or db_user.password != user.password:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Invalid Email or Password")
    
    token = access_token({"sub":db_user.email})
    return {"access_token":token, "token_type":"bearer"}


@router.post("/register", response_model=UserOut)
def register(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Email ALready Registered")
    
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user





