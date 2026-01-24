from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from models import UserRole, TechTag, ResourceCategory, PaymentStatus

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str

class UserCreate(UserBase):
    password: Optional[str] = None
    google_id: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class GoogleAuthRequest(BaseModel):
    google_token: str

class User(UserBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    role: UserRole
    is_active: bool
    is_verified: bool
    created_at: datetime

class UserWithSubscription(User):
    is_subscribed: bool
    subscription_expires: Optional[datetime] = None

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserWithSubscription

class TokenData(BaseModel):
    email: Optional[str] = None

# Resource Schemas
class ResourceBase(BaseModel):
    title: str
    description: str
    tech_tag: TechTag
    category: ResourceCategory
    snippet: Optional[str] = None
    download_url: Optional[str] = None

class ResourceCreate(ResourceBase):
    pass

class ResourceUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    tech_tag: Optional[TechTag] = None
    category: Optional[ResourceCategory] = None
    snippet: Optional[str] = None
    download_url: Optional[str] = None
    is_active: Optional[bool] = None

class Resource(ResourceBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    is_active: bool
    created_at: datetime

# Subscription Schemas
class SubscriptionBase(BaseModel):
    is_active: bool

class Subscription(SubscriptionBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    user_id: str
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    created_at: datetime

# Payment Schemas
class PaymentInitiate(BaseModel):
    email: EmailStr
    amount: int = Field(default=150000, description="Amount in kobo (₦1,500)")

class PaymentVerify(BaseModel):
    reference: str

class Payment(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    user_id: str
    amount: int
    currency: str
    paystack_reference: str
    status: PaymentStatus
    payment_method: Optional[str]
    paid_at: Optional[datetime]
    created_at: datetime

# Admin Schemas
class AdminStats(BaseModel):
    total_users: int
    paid_users: int
    total_resources: int
    monthly_revenue: int

class UserStats(BaseModel):
    id: str
    email: str
    full_name: str
    is_subscribed: bool
    subscription_expires: Optional[datetime]
    created_at: datetime

# Response Schemas
class MessageResponse(BaseModel):
    message: str

class ErrorResponse(BaseModel):
    detail: str