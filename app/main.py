from fastapi import FastAPI

from app.core.database import Base, engine

from app.models.user import User
from app.models.restaurant import Restaurant
from app.models.review import Review
from fastapi import Depends
from app.core.dependencies import get_current_user
from app.api.routes import auth
from app.api.routes import restaurant
from app.api.routes import reviews
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(reviews.router)
app.include_router(restaurant.router)

@app.get("/")
def home():
    return {
        "message": "Restaurant Review API Running"
    }

@app.get("/protected")
def protected_route(
    current_user = Depends(get_current_user)
):
    return {
        "message": f"Welcome {current_user.name}"
    }