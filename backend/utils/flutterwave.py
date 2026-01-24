import requests
import os
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

FLUTTERWAVE_SECRET_KEY = os.getenv("FLUTTERWAVE_SECRET_KEY")
FLUTTERWAVE_BASE_URL = "https://api.flutterwave.com/v3"

class FlutterwaveClient:
    def __init__(self):
        self.secret_key = FLUTTERWAVE_SECRET_KEY
        self.base_url = FLUTTERWAVE_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {self.secret_key}",
            "Content-Type": "application/json"
        }

    def initialize_payment(self, email: str, amount: int, tx_ref: str, redirect_url: str) -> Dict[str, Any]:
        """Initialize a payment transaction"""
        url = f"{self.base_url}/payments"
        data = {
            "tx_ref": tx_ref,
            "amount": amount / 100,  # Convert from kobo to naira
            "currency": "NGN",
            "redirect_url": redirect_url,
            "customer": {
                "email": email,
                "name": email.split('@')[0]
            },
            "customizations": {
                "title": "GlitchResource-NG Subscription",
                "description": "Annual subscription for Nigerian tech students",
                "logo": "https://your-replit-url.replit.app/logo.png"
            }
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def verify_transaction(self, transaction_id: str) -> Dict[str, Any]:
        """Verify a payment transaction"""
        url = f"{self.base_url}/transactions/{transaction_id}/verify"
        response = requests.get(url, headers=self.headers)
        return response.json()

    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """Verify webhook signature from Flutterwave"""
        import hmac
        import hashlib
        
        webhook_secret = os.getenv("FLUTTERWAVE_WEBHOOK_SECRET", "").encode('utf-8')
        expected_signature = hmac.new(
            webhook_secret,
            payload,
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(expected_signature, signature)

flutterwave_client = FlutterwaveClient()