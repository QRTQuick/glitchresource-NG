from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import uuid
import json

from database import get_db
from models import User, Payment, Subscription, PaymentStatus
from schemas import PaymentInitiate, PaymentVerify, Payment as PaymentSchema, MessageResponse
from utils.auth import get_current_active_user
from utils.flutterwave import flutterwave_client

router = APIRouter()

@router.post("/initialize", response_model=dict)
async def initialize_flutterwave_payment(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Initialize payment for subscription with Flutterwave"""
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
    tx_ref = f"gr_ng_{uuid.uuid4().hex[:12]}"
    amount = 150000  # ₦1,500 in kobo
    
    # Create payment record
    payment = Payment(
        user_id=current_user.id,
        amount=amount,
        paystack_reference=tx_ref,  # Reusing field for Flutterwave reference
        status=PaymentStatus.PENDING
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    
    # Initialize transaction with Flutterwave
    try:
        redirect_url = f"{os.getenv('FRONTEND_URL', 'http://localhost:3000')}/payment/callback"
        
        flutterwave_response = flutterwave_client.initialize_payment(
            email=current_user.email,
            amount=amount,
            tx_ref=tx_ref,
            redirect_url=redirect_url
        )
        
        if flutterwave_response.get("status") == "success":
            return {
                "status": "success",
                "data": {
                    "link": flutterwave_response["data"]["link"],
                    "tx_ref": tx_ref
                }
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Payment initialization failed: {flutterwave_response.get('message', 'Unknown error')}"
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
async def verify_flutterwave_payment(
    payment_data: PaymentVerify,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Verify payment and activate subscription"""
    # Find payment record
    payment = db.query(Payment).filter(
        Payment.paystack_reference == payment_data.reference,  # Using same field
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
        # Verify with Flutterwave
        flutterwave_response = flutterwave_client.verify_transaction(payment_data.reference)
        
        if (flutterwave_response.get("status") == "success" and 
            flutterwave_response["data"]["status"] == "successful"):
            
            # Update payment
            payment.status = PaymentStatus.COMPLETED
            payment.paid_at = datetime.utcnow()
            payment.payment_method = flutterwave_response["data"]["payment_type"]
            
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
async def flutterwave_webhook(request: Request, db: Session = Depends(get_db)):
    """Handle Flutterwave webhook events"""
    try:
        # Get raw body and signature
        body = await request.body()
        signature = request.headers.get("verif-hash", "")
        
        # Verify webhook signature
        if not flutterwave_client.verify_webhook_signature(body, signature):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid webhook signature"
            )
        
        # Parse webhook data
        webhook_data = json.loads(body.decode('utf-8'))
        event = webhook_data.get("event")
        data = webhook_data.get("data", {})
        
        if event == "charge.completed":
            tx_ref = data.get("tx_ref")
            if tx_ref and data.get("status") == "successful":
                # Find and update payment
                payment = db.query(Payment).filter(Payment.paystack_reference == tx_ref).first()
                if payment and payment.status == PaymentStatus.PENDING:
                    payment.status = PaymentStatus.COMPLETED
                    payment.paid_at = datetime.utcnow()
                    payment.payment_method = data.get("payment_type")
                    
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