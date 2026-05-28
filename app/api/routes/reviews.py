from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.review import Review
from app.models.restaurant import Restaurant
from app.models.user import User
from app.services.nlp_service import analyze_sentiment
from app.services.severity_service import (
    classify_severity
)
from app.schemas.review_schema import (
    ReviewCreate,
    ReviewResponse
)
from app.services.response_service import (
    generate_auto_response
)
from app.services.keyword_service import (
    extract_keywords
)
router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)

@router.post(
    "/",
    response_model=ReviewResponse
)
def create_review(
    review: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)

):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == review.restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )
    

    # NLP SENTIMENT ANALYSIS
    sentiment_result = analyze_sentiment(
        review.review_text
    )
    # SEVERITY CLASSIFICATION
    severity = classify_severity(
    review.review_text,
    sentiment_result["score"]
)
    auto_response = generate_auto_response(
        severity
)
    keywords = extract_keywords(
    review.review_text
)
    new_review = Review(
        user_id=current_user.id,
        restaurant_id=review.restaurant_id,
        rating=review.rating,
        review_text=review.review_text,
        auto_response=auto_response,
        sentiment=sentiment_result["sentiment"],
        sentiment_score=sentiment_result["score"],
        keywords=keywords,
        severity=severity
        
    )
    
    db.add(new_review)
    db.commit()
    db.refresh(new_review)

    return new_review
@router.get(
    "/restaurant/{restaurant_id}",
    response_model=list[ReviewResponse]
)
def get_restaurant_reviews(
    restaurant_id: int,
    db: Session = Depends(get_db)
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    reviews = db.query(Review).filter(
        Review.restaurant_id == restaurant_id
    ).all()

    return reviews

@router.get(
    "/{review_id}",
    response_model=ReviewResponse
)
def get_review(
    review_id: int,
    db: Session = Depends(get_db)
):

    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    return review


@router.put(
    "/{review_id}",
    response_model=ReviewResponse
)
def update_review(
    review_id: int,
    updated_review: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    # OWNER CHECK
    if review.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to update this review"
        )

    review.rating = updated_review.rating
    review.review_text = updated_review.review_text

    db.commit()
    db.refresh(review)

    return review

@router.delete("/{review_id}")
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    # OWNER CHECK
    if review.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to delete this review"
        )

    db.delete(review)
    db.commit()

    return {
        "message": "Review deleted successfully"
    }