from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base
from datetime import datetime

class Ride(Base):
    __tablename__ = "rides"
    
    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    origin_text = Column(String(500), nullable=False)
    origin_lat = Column(Float, nullable=False)
    origin_lng = Column(Float, nullable=False)
    
    dest_text = Column(String(500), nullable=False)
    dest_lat = Column(Float, nullable=False)
    dest_lng = Column(Float, nullable=False)
    
    depart_at = Column(DateTime, nullable=False)
    estimated_duration = Column(Integer, nullable=True)
    estimated_distance = Column(Float, nullable=True)
    
    seats_total = Column(Integer, nullable=False, default=4)
    seats_booked = Column(Integer, default=0)
    price_per_seat = Column(Float, nullable=False)
    
    description = Column(Text, nullable=True)
    status = Column(String(20), default="scheduled")
    is_instant_book = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    driver = relationship("User", back_populates="rides")
    bookings = relationship("Booking", back_populates="ride")