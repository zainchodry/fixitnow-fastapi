from fastapi import FastAPI
from app.routes import users,bookings,reviews,technicians,me
from app.database import *

app = FastAPI()

Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(bookings.router)
app.include_router(technicians.router)
app.include_router(reviews.router)
app.include_router(me.router)


