from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.booking import Booking
from app.models.ride import Ride
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse

router = APIRouter()

@router.post("/bookings", response_model=BookingResponse)
async def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ride = db.query(Ride).filter(Ride.id == booking_data.ride_id).first()
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    
    available_seats = ride.seats_total - ride.seats_booked
    if available_seats < booking_data.seats:
        raise HTTPException(status_code=400, detail="Not enough seats available")
    
    total_amount = ride.price_per_seat * booking_data.seats
    booking = Booking(
        passenger_id=current_user.id,
        total_amount=total_amount,
        **booking_data.dict()
    )
    
    ride.seats_booked += booking_data.seats
    db.add(booking)
    db.commit()
    db.refresh(booking)
    
    booking_data_dict = booking.__dict__
    booking_data_dict['passenger_name'] = current_user.name
    return BookingResponse(**booking_data_dict)