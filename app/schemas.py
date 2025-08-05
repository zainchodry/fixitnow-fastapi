from pydantic import BaseModel, EmailStr
from datetime import datetime




class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str




class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr

    class Config:
        orm_mode = True



class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"



class BookingCreate(BaseModel):
    service_type: str
    technician_id: int
    scheduled_time: datetime



class BookingOut(BaseModel):
    id: int
    service_type: str
    scheduled_time: datetime
    status: str
    class Config:
        orm_mode = True



class ReviewCreate(BaseModel):
    technician_id: int
    rating: int
    comment: str




class TechnicianCreate(BaseModel):
    user_id: int
    category: str
    available: str



class TechnicianOut(BaseModel):
    id: int
    category: str
    available: str
    class Config:
        orm_mode = True

