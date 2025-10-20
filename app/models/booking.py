from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    ride_id = Column(Integer, ForeignKey("rides.id"), nullable=False)
    passenger_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    seats = Column(Integer, nullable=False, default=1)
    total_amount = Column(Float, nullable=False)
    
    payment_status = Column(String(20), default="pending")
    payment_method = Column(String(50), nullable=True)
    payment_id = Column(String(100), nullable=True)
    
    status = Column(String(20), default="confirmed")
    
    pickup_text = Column(String(500), nullable=True)
    pickup_lat = Column(Float, nullable=True)
    pickup_lng = Column(Float, nullable=True)
    
    booked_at = Column(DateTime, default=datetime.utcnow)
    cancelled_at = Column(DateTime, nullable=True)
    
    ride = relationship("Ride", back_populates="bookings")
    passenger = relationship("User", back_populates="bookings")