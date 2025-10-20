from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from app.core.database import get_db
from app.dependencies.auth import get_current_user, get_current_driver
from app.models.ride import Ride
from app.models.user import User
from app.schemas.ride import RideCreate, RideResponse

router = APIRouter()

@router.post("/rides", response_model=RideResponse)
async def create_ride(
    ride_data: RideCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_driver)
):
    ride = Ride(driver_id=current_user.id, **ride_data.dict())
    db.add(ride)
    db.commit()
    db.refresh(ride)
    
    ride_data_dict = ride.__dict__
    ride_data_dict['driver_name'] = current_user.name
    ride_data_dict['driver_rating'] = current_user.rating
    return RideResponse(**ride_data_dict)

@router.get("/rides", response_model=List[RideResponse])
async def search_rides(
    origin_lat: float = Query(...),
    origin_lng: float = Query(...),
    dest_lat: float = Query(...),
    dest_lng: float = Query(...),
    depart_date: str = Query(...),
    seats: int = Query(1),
    db: Session = Depends(get_db)
):
    depart_date_obj = datetime.strptime(depart_date, "%Y-%m-%d").date()
    
    rides = db.query(Ride).join(User).filter(
        Ride.status == "scheduled",
        Ride.depart_at >= depart_date_obj,
        Ride.seats_total - Ride.seats_booked >= seats
    ).all()
    
    response_rides = []
    for ride in rides:
        ride_data = ride.__dict__
        ride_data['driver_name'] = ride.driver.name
        ride_data['driver_rating'] = ride.driver.rating
        response_rides.append(RideResponse(**ride_data))
    
    return response_rides