async def send_sms(phone: str, message: str) -> bool:
    print(f"SMS to {phone}: {message}")
    return True