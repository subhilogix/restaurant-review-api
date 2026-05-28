from pydantic import BaseModel,Field
from typing import Optional

class ReviewCreate(BaseModel):
    restaurant_id:int
    rating:int=Field(...,ge=1,le=5)
    review_text: Optional[str] = None

class ReviewResponse(BaseModel):

    id: int
    user_id: int
    restaurant_id: int
    rating: int
    review_text: str
    severity: str
    sentiment: str
    sentiment_score: float
    auto_response: str | None = None
    keywords: str | None = None
    class Config:
        from_attributes = True