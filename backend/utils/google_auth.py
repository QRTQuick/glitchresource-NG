import requests
from typing import Dict, Any, Optional
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

class GoogleAuthClient:
    def __init__(self):
        self.client_id = GOOGLE_CLIENT_ID
        self.client_secret = GOOGLE_CLIENT_SECRET

    def verify_google_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify Google OAuth token and return user info"""
        try:
            # Verify token with Google
            url = f"https://oauth2.googleapis.com/tokeninfo?id_token={token}"
            response = requests.get(url)
            
            if response.status_code != 200:
                return None
                
            user_info = response.json()
            
            # Verify the token is for our app
            if user_info.get("aud") != self.client_id:
                return None
                
            return {
                "google_id": user_info.get("sub"),
                "email": user_info.get("email"),
                "name": user_info.get("name"),
                "verified_email": user_info.get("email_verified", False)
            }
            
        except Exception as e:
            print(f"Google token verification error: {e}")
            return None

    def get_user_info_from_access_token(self, access_token: str) -> Optional[Dict[str, Any]]:
        """Get user info using Google access token"""
        try:
            url = "https://www.googleapis.com/oauth2/v2/userinfo"
            headers = {"Authorization": f"Bearer {access_token}"}
            response = requests.get(url, headers=headers)
            
            if response.status_code != 200:
                return None
                
            return response.json()
            
        except Exception as e:
            print(f"Google user info error: {e}")
            return None

google_auth_client = GoogleAuthClient()