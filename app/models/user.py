from sqlalchemy import Column, String, Boolean, DateTime, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String(15), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    name = Column(String(100), nullable=False)
    
    is_driver = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    profile_picture = Column(String(500), nullable=True)
    
    rating = Column(String(5), default="0.0")
    total_rides = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    rides = relationship("Ride", back_populates="driver")
    bookings = relationship("Booking", back_populates="passenger")

class DriverProfile(Base):
    __tablename__ = "driver_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    vehicle_model = Column(String(100), nullable=False)
    vehicle_number = Column(String(20), nullable=False)
    vehicle_color = Column(String(30), nullable=True)
    license_number = Column(String(50), nullable=False)
    
    is_verified = Column(Boolean, default=False)
    verified_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")