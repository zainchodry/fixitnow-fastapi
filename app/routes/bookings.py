from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends, status
from app.database import *
from app.models import *
from app.schemas import *
from app import models 
from app.utils.jwt_handler import *



router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/", response_model=BookingOut)
def add_booking(booking:BookingCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    if current_user.role != "customer":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Only Customer Create Bookings")
    
    booking_db = models.Booking(**booking.dict, customer_id = current_user.id)
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db




@router.get("/", response_model=list[BookingOut])
def get_booking(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    booking_db = db.query(models.Booking).filter_by(models.Booking.customer_id == current_user.id).all()
    return booking_db





