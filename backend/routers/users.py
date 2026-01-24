from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import get_db
from models import User, Subscription
from schemas import UserWithSubscription
from utils.auth import get_current_active_user

router = APIRouter()

@router.get("/me", response_model=UserWithSubscription)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current user information with subscription status"""
    subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id).first()
    
    is_subscribed = False
    subscription_expires = None
    
    if subscription and subscription.is_active and subscription.end_date:
        is_subscribed = subscription.end_date > datetime.utcnow()
        subscription_expires = subscription.end_date
    
    return UserWithSubscription(
        id=current_user.id,
        email=current_user.email,
        full_name=current_user.full_name,
        role=current_user.role,
        is_active=current_user.is_active,
        is_verified=current_user.is_verified,
        created_at=current_user.created_at,
        is_subscribed=is_subscribed,
        subscription_expires=subscription_expires
    )

@router.get("/subscription-status")
async def get_subscription_status(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get detailed subscription status"""
    subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id).first()
    
    if not subscription:
        return {
            "is_subscribed": False,
            "status": "no_subscription",
            "message": "No active subscription found"
        }
    
    now = datetime.utcnow()
    is_active = subscription.is_active and subscription.end_date and subscription.end_date > now
    
    if is_active:
        days_remaining = (subscription.end_date - now).days
        return {
            "is_subscribed": True,
            "status": "active",
            "start_date": subscription.start_date,
            "end_date": subscription.end_date,
            "days_remaining": days_remaining,
            "message": f"Subscription active for {days_remaining} more days"
        }
    else:
        return {
            "is_subscribed": False,
            "status": "expired",
            "end_date": subscription.end_date,
            "message": "Subscription has expired"
        }