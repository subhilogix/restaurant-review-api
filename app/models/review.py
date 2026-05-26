from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)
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

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id")
    )

    rating = Column(Integer, nullable=False)

    review_text = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    user = relationship(
        "User",
        back_populates="reviews"
    )

    restaurant = relationship(
        "Restaurant",
        back_populates="reviews"
    )