import random
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import store_otp, verify_otp

def generate_otp() -> str:
    return str(random.randint(100000, 999999))

async def request_otp(phone: str, db: Session):
    otp = generate_otp()
    store_otp(phone, otp)
    print(f"OTP for {phone}: {otp}")  # Remove in production
    return {"message": "OTP sent successfully"}

def verify_otp_and_login(phone: str, otp: str, db: Session):
    if not verify_otp(phone, otp):
        raise ValueError("Invalid OTP")
    
    user = db.query(User).filter(User.phone == phone).first()
    if not user:
        user = User(phone=phone, name=f"User_{phone}")
        db.add(user)
        db.commit()
        db.refresh(user)
    
    return user