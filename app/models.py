from sqlalchemy import Integer, String, Column, ForeignKey, Float, Text,Enum,DateTime
from app.database import Base
from sqlalchemy.orm import relationship
import enum



class RoleEnum(str, enum.Enum):
    admin = "admin"
    customer = "customer"
    technician = "technician"


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False, unique=True)
    password = Column(String, nullable = False)
    role = Column(Enum(RoleEnum), default="customer")
    bookings = relationship("Booking", back_populates="customer")
    reviews = relationship("Review", back_populates="user")

    def __repr__(self):
        return self.username
    



class Technician(Base):
    __tablename__ = "technicians"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category = Column(String)
    available = Column(String)
    user = relationship("User")
    bookings = relationship("Booking", back_populates="technician")

class BookingStatusEnum(str, enum.Enum):
    pending = "pending"
    accepted = "accepted"
    completed = "completed"
    cancelled = "cancelled"



class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("users.id"))
    technician_id = Column(Integer, ForeignKey("technicians.id"))
    service_type = Column(String)
    scheduled_time = Column(DateTime)
    status = Column(Enum(BookingStatusEnum), default="pending")
    customer = relationship("User", back_populates="bookings")
    technician = relationship("Technician", back_populates="bookings")

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    technician_id = Column(Integer, ForeignKey("technicians.id"))
    rating = Column(Integer)
    comment = Column(String)
    user = relationship("User", back_populates="reviews")


