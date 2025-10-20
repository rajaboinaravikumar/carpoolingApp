from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BookingBase(BaseModel):
    ride_id: int
    seats: int
    pickup_text: Optional[str] = None

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: int
    passenger_id: int
    total_amount: float
    status: str
    payment_status: str
    booked_at: datetime
    passenger_name: str
    
    class Config:
        from_attributes = True