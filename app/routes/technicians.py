from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends, status
from app.database import *
from app.utils.jwt_handler import *
from app.models import *
from app.schemas import *
from app import models



router = APIRouter()



@router.post("/technisians", response_model=TechnicianOut)
def add_technisian(tech:TechnicianCreate, db:Session = Depends(get_db)):
    db_technisian = models.Technician(**tech.dict())
    db.add(db_technisian)
    db.commit()
    db.refresh(db_technisian)

    return db_technisian





@router.get("/technisians", response_model=list[TechnicianOut])
def get_technisians(db:Session = Depends(get_db)):
    db_tech = db.query(models.Technician).all()

    return db_tech




