from pydantic import BaseModel
from typing import Optional

class RestaurantCreate(BaseModel):
    name:str
    location:str
    cuisine: Optional[str] = None

class RestaurantResponse(BaseModel):
    id: int
    name: str
    location: str
    cuisine: Optional[str] = None
    average_rating:float

    class Config:
        from_attributes = True