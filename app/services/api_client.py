"""
HTTP client for API Backend
"""
import httpx
import os
from typing import Optional, Dict, Any

API_BACKEND_URL = os.getenv("API_BACKEND_URL", "http://api-backend:8000")


class APIClient:
    """HTTP client for calling API Backend"""
    
    def __init__(self):
        self.base_url = API_BACKEND_URL
        self.client = httpx.AsyncClient(base_url=self.base_url, timeout=30.0)
    
    async def get_user(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get user by ID"""
        response = await self.client.get(f"/api/v1/users/{user_id}")
        if response.status_code == 200:
            return response.json()
        return None
    
    async def create_user(self, user_id: int, username: Optional[str] = None):
        """Create or update user"""
        response = await self.client.post(
            f"/api/v1/users/{user_id}",
            json={"username": username} if username else {}
        )
        return response.json()
    
    async def get_subscription(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Get subscription for user"""
        response = await self.client.get(f"/api/v1/subscriptions/{user_id}")
        if response.status_code == 200:
            return response.json()
        return None
    
    async def create_subscription(self, user_id: int, plan_name: str):
        """Create subscription"""
        response = await self.client.post(
            f"/api/v1/subscriptions/{user_id}",
            json={"plan_name": plan_name}
        )
        return response.json()


# Global instance
api_client = APIClient()

