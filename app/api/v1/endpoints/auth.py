from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import create_access_token
from app.schemas.auth import OTPRequest, OTPVerify, Token
from app.services.auth import request_otp, verify_otp_and_login

router = APIRouter()

@router.post("/otp/request")
async def request_otp_endpoint(data: OTPRequest, db: Session = Depends(get_db)):
    return await request_otp(data.phone, db)

@router.post("/otp/verify", response_model=Token)
async def verify_otp_endpoint(data: OTPVerify, db: Session = Depends(get_db)):
    user = verify_otp_and_login(data.phone, data.otp, db)
    access_token = create_access_token(subject=user.id)
    return Token(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        is_driver=user.is_driver
    )