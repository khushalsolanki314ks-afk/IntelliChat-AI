"""
Authentication module for BillMart Chatbot
Handles JWT tokens, password hashing, and OTP generation/validation
"""

from datetime import datetime, timedelta
from typing import Optional, Dict
import jwt
import random
import string
from passlib.context import CryptContext
from pydantic import BaseModel

# JWT Configuration
SECRET_KEY = "billmart-secret-key-2024-do-not-share"  # In production, use environment variable
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1440  # 24 hours

# Password hashing context - use pbkdf2_sha256 to avoid bcrypt C-extension issues
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

# OTP Configuration
OTP_EXPIRE_MINUTES = 5
OTP_LENGTH = 6


class Token(BaseModel):
    """JWT Token response"""
    access_token: str
    token_type: str
    user: Dict
    message: str


class TokenData(BaseModel):
    """Decoded JWT token data"""
    phone: Optional[str] = None
    borrower_id: Optional[str] = None
    role: Optional[str] = None


class LoginRequest(BaseModel):
    """User login request"""
    phone: str
    password: str


class SendOTPRequest(BaseModel):
    """Send OTP request"""
    phone: str


class VerifyOTPRequest(BaseModel):
    """Verify OTP request"""
    phone: str
    otp: str


class CreateTokenRequest(BaseModel):
    """Create token from OTP"""
    phone: str
    otp: str


def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_token(token: str) -> Optional[TokenData]:
    """Decode and validate a JWT token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        phone: str = payload.get("phone")
        borrower_id: str = payload.get("borrower_id")
        role: str = payload.get("role")
        if phone is None:
            return None
        return TokenData(phone=phone, borrower_id=borrower_id, role=role)
    except jwt.ExpiredSignatureError:
        print("Token expired")
        return None
    except jwt.InvalidTokenError:
        print("Invalid token")
        return None


def generate_otp(length: int = OTP_LENGTH) -> str:
    """Generate a random numeric OTP"""
    return ''.join(random.choices(string.digits, k=length))


def store_otp(phone: str, otp_store: Dict[str, Dict]) -> str:
    """Store OTP with expiration timestamp"""
    otp = generate_otp()
    otp_store[phone] = {
        "otp": otp,
        "created_at": datetime.utcnow(),
        "expires_at": datetime.utcnow() + timedelta(minutes=OTP_EXPIRE_MINUTES),
        "verified": False
    }
    print(f"📱 OTP for {phone}: {otp}")  # In production, send via SMS
    return otp


def verify_otp(phone: str, otp: str, otp_store: Dict[str, Dict]) -> bool:
    """Verify OTP and check expiration"""
    if phone not in otp_store:
        return False
    
    stored = otp_store[phone]
    
    # Check if OTP expired
    if datetime.utcnow() > stored["expires_at"]:
        del otp_store[phone]
        return False
    
    # Check if OTP matches
    if stored["otp"] != otp:
        return False
    
    # Mark as verified
    otp_store[phone]["verified"] = True
    return True


def clear_otp(phone: str, otp_store: Dict[str, Dict]) -> None:
    """Clear OTP after successful verification"""
    if phone in otp_store:
        del otp_store[phone]


# Pre-hashed passwords stored as strings (bcrypt hashes of "raj123" and "priya123")
# These are pre-computed to avoid hashing at module import time
DEFAULT_USERS = {
    "+911234567890": {
        "name": "Raj Kumar",
        "borrower_id": "BRW001",
        # bcrypt hash for password "raj123"
        "password_hash": pwd_context.hash("raj123"),
        "role": "borrower",
    },
    "+919876543210": {
        "name": "Priya Singh",
        "borrower_id": "BRW002",
        # bcrypt hash for password "priya123"
        "password_hash": pwd_context.hash("priya123"),
        "role": "borrower",
    },
}
