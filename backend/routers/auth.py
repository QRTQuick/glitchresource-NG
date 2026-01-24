from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from database import get_db
from models import User, Subscription
from schemas import UserCreate, UserLogin, Token, GoogleAuthRequest, UserWithSubscription
from utils.auth import verify_password, get_password_hash, create_access_token
from utils.google_auth import google_auth_client

router = APIRouter()

def get_user_with_subscription_status(user: User, db: Session) -> UserWithSubscription:
    """Convert User model to UserWithSubscription schema"""
    subscription = db.query(Subscription).filter(Subscription.user_id == user.id).first()
    
    is_subscribed = False
    subscription_expires = None
    
    if subscription and subscription.is_active and subscription.end_date:
        is_subscribed = subscription.end_date > datetime.utcnow()
        subscription_expires = subscription.end_date
    
    return UserWithSubscription(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=user.role,
        is_active=user.is_active,
        is_verified=user.is_verified,
        created_at=user.created_at,
        is_subscribed=is_subscribed,
        subscription_expires=subscription_expires
    )

@router.post("/signup", response_model=Token)
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = None
    if user_data.password:
        hashed_password = get_password_hash(user_data.password)
    
    db_user = User(
        email=user_data.email,
        full_name=user_data.full_name,
        hashed_password=hashed_password,
        google_id=user_data.google_id,
        is_verified=bool(user_data.google_id)  # Auto-verify Google users
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Create access token
    access_token = create_access_token(data={"sub": db_user.email})
    user_with_subscription = get_user_with_subscription_status(db_user, db)
    
    return Token(
        access_token=access_token,
        user=user_with_subscription
    )

@router.post("/login", response_model=Token)
async def login(user_credentials: UserLogin, db: Session = Depends(get_db)):
    # Find user
    user = db.query(User).filter(User.email == user_credentials.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Verify password
    if not user.hashed_password or not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    user_with_subscription = get_user_with_subscription_status(user, db)
    
    return Token(
        access_token=access_token,
        user=user_with_subscription
    )

@router.post("/google", response_model=Token)
async def google_auth(auth_request: GoogleAuthRequest, db: Session = Depends(get_db)):
    # Verify Google token
    google_user_info = google_auth_client.verify_google_token(auth_request.google_token)
    if not google_user_info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Google token"
        )
    
    # Check if user exists
    user = db.query(User).filter(User.email == google_user_info["email"]).first()
    
    if not user:
        # Create new user
        user = User(
            email=google_user_info["email"],
            full_name=google_user_info["name"],
            google_id=google_user_info["google_id"],
            is_verified=google_user_info["verified_email"]
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    else:
        # Update Google ID if not set
        if not user.google_id:
            user.google_id = google_user_info["google_id"]
            user.is_verified = google_user_info["verified_email"]
            db.commit()
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    user_with_subscription = get_user_with_subscription_status(user, db)
    
    return Token(
        access_token=access_token,
        user=user_with_subscription
    )