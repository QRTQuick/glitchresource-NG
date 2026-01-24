from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from datetime import datetime, timedelta
import uuid
import os

from database import get_db
from models import User, Resource, Payment, Subscription, PaymentStatus
from schemas import (
    ResourceCreate, ResourceUpdate, Resource as ResourceSchema,
    AdminStats, UserStats, MessageResponse
)
from utils.auth import require_admin

router = APIRouter()

@router.get("/stats", response_model=AdminStats)
async def get_admin_stats(
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get platform statistics"""
    # Total users
    total_users = db.query(User).count()
    
    # Paid users (users with active subscriptions)
    paid_users = db.query(User).join(Subscription).filter(
        Subscription.is_active == True,
        Subscription.end_date > datetime.utcnow()
    ).count()
    
    # Total resources
    total_resources = db.query(Resource).filter(Resource.is_active == True).count()
    
    # Monthly revenue (completed payments in last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    monthly_revenue = db.query(func.sum(Payment.amount)).filter(
        Payment.status == PaymentStatus.COMPLETED,
        Payment.paid_at >= thirty_days_ago
    ).scalar() or 0
    
    return AdminStats(
        total_users=total_users,
        paid_users=paid_users,
        total_resources=total_resources,
        monthly_revenue=monthly_revenue
    )

@router.get("/users", response_model=List[UserStats])
async def get_all_users(
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get all users with subscription status"""
    users = db.query(User).all()
    user_stats = []
    
    for user in users:
        subscription = db.query(Subscription).filter(Subscription.user_id == user.id).first()
        
        is_subscribed = False
        subscription_expires = None
        
        if subscription and subscription.is_active and subscription.end_date:
            is_subscribed = subscription.end_date > datetime.utcnow()
            subscription_expires = subscription.end_date
        
        user_stats.append(UserStats(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            is_subscribed=is_subscribed,
            subscription_expires=subscription_expires,
            created_at=user.created_at
        ))
    
    return user_stats

@router.get("/resources", response_model=List[ResourceSchema])
async def get_all_resources(
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get all resources (including inactive)"""
    resources = db.query(Resource).order_by(Resource.created_at.desc()).all()
    return resources

@router.post("/resources", response_model=ResourceSchema)
async def create_resource(
    resource_data: ResourceCreate,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Create a new resource"""
    resource = Resource(
        id=uuid.uuid4(),
        title=resource_data.title,
        description=resource_data.description,
        tech_tag=resource_data.tech_tag,
        category=resource_data.category,
        snippet=resource_data.snippet,
        download_url=resource_data.download_url,
        is_active=True
    )
    
    db.add(resource)
    db.commit()
    db.refresh(resource)
    
    return resource

@router.put("/resources/{resource_id}", response_model=ResourceSchema)
async def update_resource(
    resource_id: str,
    resource_data: ResourceUpdate,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Update a resource"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    # Update fields
    update_data = resource_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(resource, field, value)
    
    db.commit()
    db.refresh(resource)
    
    return resource

@router.delete("/resources/{resource_id}", response_model=MessageResponse)
async def delete_resource(
    resource_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Delete (deactivate) a resource"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    resource.is_active = False
    db.commit()
    
    return MessageResponse(message="Resource deleted successfully")

@router.post("/resources/{resource_id}/upload")
async def upload_resource_file(
    resource_id: str,
    file: UploadFile = File(...),
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Upload a file for a resource"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    # Check file extension
    allowed_extensions = os.getenv("ALLOWED_EXTENSIONS", ".zip,.tar.gz,.json,.md").split(",")
    file_extension = os.path.splitext(file.filename)[1].lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(allowed_extensions)}"
        )
    
    # Check file size
    max_size = int(os.getenv("MAX_FILE_SIZE", 10485760))  # 10MB default
    if file.size > max_size:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Maximum size: {max_size / 1024 / 1024}MB"
        )
    
    # Create upload directory
    upload_dir = os.getenv("UPLOAD_DIR", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    
    # Save file
    file_path = os.path.join(upload_dir, f"{resource_id}_{file.filename}")
    
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Update resource with file path
        resource.file_path = file_path
        resource.download_url = f"/api/admin/resources/{resource_id}/download"
        db.commit()
        
        return {
            "message": "File uploaded successfully",
            "file_path": file_path,
            "download_url": resource.download_url
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"File upload failed: {str(e)}"
        )

@router.get("/resources/{resource_id}/download")
async def download_resource_file(
    resource_id: str,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Download a resource file (admin only for now)"""
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource or not resource.file_path:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource file not found"
        )
    
    if not os.path.exists(resource.file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found on server"
        )
    
    from fastapi.responses import FileResponse
    return FileResponse(
        path=resource.file_path,
        filename=os.path.basename(resource.file_path),
        media_type='application/octet-stream'
    )