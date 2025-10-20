from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User, DriverProfile
from app.schemas.user import UserResponse, UserUpdate, DriverProfileCreate, DriverProfileResponse

router = APIRouter()

@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=UserResponse)
async def update_user_profile(
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    for field, value in user_data.dict(exclude_unset=True).items():
        setattr(current_user, field, value)
    db.commit()
    db.refresh(current_user)
    return current_user

@router.post("/driver/profile", response_model=DriverProfileResponse)
async def create_driver_profile(
    profile_data: DriverProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    profile = DriverProfile(user_id=current_user.id, **profile_data.dict())
    current_user.is_driver = True
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile