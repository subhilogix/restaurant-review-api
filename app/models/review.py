from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func
from sqlalchemy import DateTime
from sqlalchemy import Text,Float
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Review(Base):

    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )
    sentiment = Column(String, default="neutral")
    auto_response = Column(Text, nullable=True)
    sentiment_score = Column(Float, default=0.0)
    severity = Column(String, default="low")
    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id")
    )
    keywords = Column(Text, nullable=True)

    rating = Column(Integer, nullable=False)

    review_text = Column(
        String,
        nullable=False
    )

    created_at = Column(
    DateTime(timezone=True),
    server_default=func.now()
)

    user = relationship(
        "User",
        back_populates="reviews"
    )

    restaurant = relationship(
        "Restaurant",
        back_populates="reviews"
    )