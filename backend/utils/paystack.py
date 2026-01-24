import requests
import os
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

PAYSTACK_SECRET_KEY = os.getenv("PAYSTACK_SECRET_KEY")
PAYSTACK_BASE_URL = "https://api.paystack.co"

class PaystackClient:
    def __init__(self):
        self.secret_key = PAYSTACK_SECRET_KEY
        self.base_url = PAYSTACK_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {self.secret_key}",
            "Content-Type": "application/json"
        }

    def initialize_transaction(self, email: str, amount: int, reference: str) -> Dict[str, Any]:
        """Initialize a payment transaction"""
        url = f"{self.base_url}/transaction/initialize"
        data = {
            "email": email,
            "amount": amount,  # Amount in kobo
            "reference": reference,
            "currency": "NGN",
            "callback_url": os.getenv("FRONTEND_URL", "http://localhost:3000") + "/payment/callback"
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def verify_transaction(self, reference: str) -> Dict[str, Any]:
        """Verify a payment transaction"""
        url = f"{self.base_url}/transaction/verify/{reference}"
        response = requests.get(url, headers=self.headers)
        return response.json()

    def create_subscription_plan(self, name: str, amount: int, interval: str = "annually") -> Dict[str, Any]:
        """Create a subscription plan"""
        url = f"{self.base_url}/plan"
        data = {
            "name": name,
            "amount": amount,
            "interval": interval,
            "currency": "NGN"
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def create_subscription(self, customer_email: str, plan_code: str) -> Dict[str, Any]:
        """Create a subscription"""
        url = f"{self.base_url}/subscription"
        data = {
            "customer": customer_email,
            "plan": plan_code
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """Verify webhook signature from Paystack"""
        import hmac
        import hashlib
        
        webhook_secret = os.getenv("PAYSTACK_WEBHOOK_SECRET", "").encode('utf-8')
        expected_signature = hmac.new(
            webhook_secret,
            payload,
            hashlib.sha512
        ).hexdigest()
        
        return hmac.compare_digest(expected_signature, signature)

paystack_client = PaystackClient()