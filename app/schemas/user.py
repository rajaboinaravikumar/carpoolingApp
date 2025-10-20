from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    phone: str
    email: Optional[EmailStr] = None
    name: str

class UserResponse(UserBase):
    id: int
    is_driver: bool
    is_verified: bool
    rating: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None

class DriverProfileCreate(BaseModel):
    vehicle_model: str
    vehicle_number: str
    vehicle_color: Optional[str] = None
    license_number: str

class DriverProfileResponse(DriverProfileCreate):
    id: int
    user_id: int
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True