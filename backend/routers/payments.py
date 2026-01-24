from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import uuid
import json

from database import get_db
from models import User, Payment, Subscription, PaymentStatus
from schemas import PaymentInitiate, PaymentVerify, Payment as PaymentSchema, MessageResponse
from utils.auth import get_current_active_user
from utils.paystack import paystack_client

router = APIRouter()

@router.post("/initialize", response_model=dict)
async def initialize_payment(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Initialize payment for subscription"""
    # Check if user already has active subscription
    existing_subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.is_active == True
    ).first()
    
    if existing_subscription and existing_subscription.end_date > datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already has an active subscription"
        )
    
    # Generate unique reference
    reference = f"gr_ng_{uuid.uuid4().hex[:12]}"
    amount = 150000  # ₦1,500 in kobo
    
    # Create payment record
    payment = Payment(
        user_id=current_user.id,
        amount=amount,
        paystack_reference=reference,
        status=PaymentStatus.PENDING
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    
    # Initialize transaction with Paystack
    try:
        paystack_response = paystack_client.initialize_transaction(
            email=current_user.email,
            amount=amount,
            reference=reference
        )
        
        if paystack_response.get("status"):
            # Update payment with access code
            payment.paystack_access_code = paystack_response["data"]["access_code"]
            db.commit()
            
            return {
                "status": "success",
                "data": {
                    "authorization_url": paystack_response["data"]["authorization_url"],
                    "access_code": paystack_response["data"]["access_code"],
                    "reference": reference
                }
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Payment initialization failed: {paystack_response.get('message', 'Unknown error')}"
            )
            
    except Exception as e:
        # Update payment status to failed
        payment.status = PaymentStatus.FAILED
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Payment initialization error: {str(e)}"
        )

@router.post("/verify", response_model=dict)
async def verify_payment(
    payment_data: PaymentVerify,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Verify payment and activate subscription"""
    # Find payment record
    payment = db.query(Payment).filter(
        Payment.paystack_reference == payment_data.reference,
        Payment.user_id == current_user.id
    ).first()
    
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment record not found"
        )
    
    if payment.status == PaymentStatus.COMPLETED:
        return {
            "status": "success",
            "message": "Payment already verified and subscription activated"
        }
    
    try:
        # Verify with Paystack
        paystack_response = paystack_client.verify_transaction(payment_data.reference)
        
        if paystack_response.get("status") and paystack_response["data"]["status"] == "success":
            # Update payment
            payment.status = PaymentStatus.COMPLETED
            payment.paid_at = datetime.utcnow()
            payment.payment_method = paystack_response["data"]["channel"]
            
            # Create or update subscription
            subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id).first()
            
            start_date = datetime.utcnow()
            end_date = start_date + timedelta(days=365)  # 1 year subscription
            
            if subscription:
                subscription.is_active = True
                subscription.start_date = start_date
                subscription.end_date = end_date
            else:
                subscription = Subscription(
                    user_id=current_user.id,
                    is_active=True,
                    start_date=start_date,
                    end_date=end_date
                )
                db.add(subscription)
            
            db.commit()
            
            return {
                "status": "success",
                "message": "Payment verified and subscription activated",
                "subscription": {
                    "start_date": start_date.isoformat(),
                    "end_date": end_date.isoformat(),
                    "is_active": True
                }
            }
        else:
            payment.status = PaymentStatus.FAILED
            db.commit()
            
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment verification failed"
            )
            
    except Exception as e:
        payment.status = PaymentStatus.FAILED
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Payment verification error: {str(e)}"
        )

@router.post("/webhook")
async def paystack_webhook(request: Request, db: Session = Depends(get_db)):
    """Handle Paystack webhook events"""
    try:
        # Get raw body and signature
        body = await request.body()
        signature = request.headers.get("x-paystack-signature", "")
        
        # Verify webhook signature
        if not paystack_client.verify_webhook_signature(body, signature):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid webhook signature"
            )
        
        # Parse webhook data
        webhook_data = json.loads(body.decode('utf-8'))
        event = webhook_data.get("event")
        data = webhook_data.get("data", {})
        
        if event == "charge.success":
            reference = data.get("reference")
            if reference:
                # Find and update payment
                payment = db.query(Payment).filter(Payment.paystack_reference == reference).first()
                if payment and payment.status == PaymentStatus.PENDING:
                    payment.status = PaymentStatus.COMPLETED
                    payment.paid_at = datetime.utcnow()
                    payment.payment_method = data.get("channel")
                    
                    # Activate subscription
                    subscription = db.query(Subscription).filter(Subscription.user_id == payment.user_id).first()
                    start_date = datetime.utcnow()
                    end_date = start_date + timedelta(days=365)
                    
                    if subscription:
                        subscription.is_active = True
                        subscription.start_date = start_date
                        subscription.end_date = end_date
                    else:
                        subscription = Subscription(
                            user_id=payment.user_id,
                            is_active=True,
                            start_date=start_date,
                            end_date=end_date
                        )
                        db.add(subscription)
                    
                    db.commit()
        
        return {"status": "success"}
        
    except Exception as e:
        print(f"Webhook error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Webhook processing failed"
        )

@router.get("/history", response_model=list[PaymentSchema])
async def get_payment_history(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get user's payment history"""
    payments = db.query(Payment).filter(Payment.user_id == current_user.id).order_by(Payment.created_at.desc()).all()
    return payments