from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from database import get_db
from models import User, Resource, ResourceCategory, TechTag
from schemas import Resource as ResourceSchema
from utils.auth import get_current_active_user

router = APIRouter()

@router.get("/", response_model=List[ResourceSchema])
async def get_resources(
    category: Optional[ResourceCategory] = Query(None, description="Filter by category"),
    tech_tag: Optional[TechTag] = Query(None, description="Filter by technology"),
    search: Optional[str] = Query(None, description="Search in title and description"),
    skip: int = Query(0, ge=0, description="Number of resources to skip"),
    limit: int = Query(100, ge=1, le=100, description="Number of resources to return"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all resources (filtered) - All resources are FREE!"""
    query = db.query(Resource).filter(Resource.is_active == True)
    
    if category:
        query = query.filter(Resource.category == category)
    
    if tech_tag:
        query = query.filter(Resource.tech_tag == tech_tag)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            (Resource.title.ilike(search_term)) | 
            (Resource.description.ilike(search_term))
        )
    
    resources = query.offset(skip).limit(limit).all()
    return resources

@router.get("/{resource_id}", response_model=ResourceSchema)
async def get_resource(
    resource_id: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get a specific resource - FREE for all users!"""
    resource = db.query(Resource).filter(
        Resource.id == resource_id,
        Resource.is_active == True
    ).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    return resource

@router.get("/{resource_id}/content")
async def get_resource_content(
    resource_id: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get resource content - FREE for all users! No subscription required."""
    resource = db.query(Resource).filter(
        Resource.id == resource_id,
        Resource.is_active == True
    ).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    return {
        "id": resource.id,
        "title": resource.title,
        "snippet": resource.snippet,
        "download_url": resource.download_url,
        "file_path": resource.file_path,
        "message": "All resources are FREE for Nigerian students! 🇳🇬"
    }

@router.get("/categories/list")
async def get_categories():
    """Get all available resource categories"""
    return [{"value": cat.value, "label": cat.value} for cat in ResourceCategory]

@router.get("/tech-tags/list")
async def get_tech_tags():
    """Get all available technology tags"""
    return [{"value": tag.value, "label": tag.value} for tag in TechTag]