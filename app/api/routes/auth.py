
from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from fastapi.security import (
    OAuth2PasswordRequestForm
)

from app.core.database import get_db

from app.models.user import User

from app.schemas.user_schema import (
    UserCreate
)

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

# =====================================================
# ROUTER
# =====================================================

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# =====================================================
# REGISTER USER
# =====================================================

@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    # CHECK IF USER EXISTS

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # CREATE USER

    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(
            user.password
        )
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message":
        "User registered successfully"
    }

# =====================================================
# LOGIN USER
# =====================================================

@router.post("/login")
def login_user(

    form_data: OAuth2PasswordRequestForm = Depends(),

    db: Session = Depends(get_db)

):

    """
    OAuth2PasswordRequestForm expects:
    username + password

    We use:
    email as username
    """

    # FIND USER BY EMAIL

    db_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    # USER NOT FOUND

    if not db_user:

        raise HTTPException(
            status_code=401,
            detail=(
                "User not found. "
                "Please register first."
            )
        )

    # INVALID PASSWORD

    if not verify_password(
        form_data.password,
        db_user.hashed_password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    # CREATE JWT TOKEN

    access_token = create_access_token(
        data={
            "sub": db_user.email
        }
    )

    return {

        "access_token": access_token,

        "token_type": "bearer"
    }

