from typing import Optional
from datetime import datetime
from dataclasses import dataclass

@dataclass
class UserDTO:
    user_id: str
    name: str
    email: str
    created_at: Optional[datetime]

@dataclass
class UserRegistrationDTO:
    name: str
    email: str
    password: str

@dataclass
class UserLoginDTO:
    email: str
    password: str

@dataclass
class AuthTokensDTO:
    access_token: str
    refresh_token: str

@dataclass
class TokenRefreshDTO:
    refresh_token: str
