from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RideBase(BaseModel):
    origin_text: str
    origin_lat: float
    origin_lng: float
    dest_text: str
    dest_lat: float
    dest_lng: float
    depart_at: datetime
    seats_total: int
    price_per_seat: float
    description: Optional[str] = None

class RideCreate(RideBase):
    pass

class RideResponse(RideBase):
    id: int
    driver_id: int
    seats_booked: int
    status: str
    created_at: datetime
    driver_name: str
    driver_rating: str
    
    class Config:
        from_attributes = True