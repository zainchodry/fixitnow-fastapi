from sqlalchemy.orm import Session
from app.schemas import *
from app.utils.jwt_handler import *
from app.models import *
from app import models
from fastapi import APIRouter, HTTPException, Depends, status


router = APIRouter()

@router.get("/me", response_model=UserOut)
def get_me(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return current_user


