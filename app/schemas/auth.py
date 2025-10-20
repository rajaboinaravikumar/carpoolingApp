from pydantic import BaseModel
from typing import Optional

class OTPRequest(BaseModel):
    phone: str

class OTPVerify(BaseModel):
    phone: str
    otp: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    is_driver: bool