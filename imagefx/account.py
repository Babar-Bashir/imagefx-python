"""Account management for the ImageFX library."""

import time
from typing import Dict, Any, Optional
from .constants import DEFAULT_HEADERS
from .errors import AccountError
import requests


class Account:
    """Represents a user account and manages session information, cookies, etc."""
    
    def __init__(self, cookie: str):
        if not cookie or not cookie.strip():
            raise AccountError("Cookie is required and cannot be empty")
        
        self.cookie = cookie
        self.user: Optional[Dict[str, Any]] = None
        self.token: Optional[str] = None
        self.token_expiry: Optional[float] = None
    
    def refresh_session(self) -> None:
        """Regenerates and updates authorization token internally."""
        session_result = self._fetch_session()
        
        if not session_result or not session_result.get('access_token') or \
           not session_result.get('expires') or not session_result.get('user'):
            raise AccountError(f"Session response is missing some fields: \n{session_result}")
        
        self.user = session_result['user']
        self.token = session_result['access_token']
        # Convert the expires string to a timestamp
        import datetime
        expires_dt = datetime.datetime.fromisoformat(session_result['expires'].replace('Z', '+00:00'))
        self.token_expiry = expires_dt.timestamp()
    
    def is_token_expired(self) -> bool:
        """Check if current authorization token is expired (buffer: 30s)."""
        if not self.token or not self.token_expiry:
            return True
        
        # Check if token expires within 30 seconds
        return self.token_expiry <= (time.time() + 30)
    
    def get_auth_headers(self) -> Dict[str, str]:
        """Returns headers object for authenticated requests."""
        if not self.token:
            raise AccountError("Cookie or Token is still missing after refresh")
        
        headers = DEFAULT_HEADERS.copy()
        headers.update({
            "Cookie": self.cookie,
            "Authorization": f"Bearer {self.token}",
        })
        return headers
    
    def _fetch_session(self) -> Dict[str, Any]:
        """Fetches session update request's json from labs.google."""
        headers = DEFAULT_HEADERS.copy()
        headers["Cookie"] = self.cookie
        
        response = requests.get("https://labs.google/fx/api/auth/session", headers=headers)
        
        if not response.ok:
            raise AccountError(f"Authentication failed ({response.status_code}): {response.text}")
        
        session_data = response.json()
        
        if not session_data.get('access_token') or not session_data.get('expires') or not session_data.get('user'):
            raise AccountError("Invalid session response: missing required fields")
        
        return session_data