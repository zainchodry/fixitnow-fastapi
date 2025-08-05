from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app import models
from fastapi import APIRouter, HTTPException, Depends, status
from app import models
from app.database import *
from app.utils.jwt_handler import *




router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/", status_code=201)
def add_reviews(reviews:ReviewCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    if current_user.role != "customer":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Only Customers Can Reviews")
    
    db_review = models.Review(**reviews.dict(), user_id = current_user.id)
    db.add(db_review)
    db.commit()
    return {"message":"Reviews Submitted"}

