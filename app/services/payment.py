class PaymentService:
    def __init__(self):
        self.mock_payments = {}
    
    async def create_payment_intent(self, amount: float, currency: str = "INR"):
        return {
            "payment_id": "mock_payment_123",
            "amount": amount,
            "currency": currency,
            "status": "created"
        }
    
    async def verify_payment(self, payment_id: str):
        return True, {"status": "success"}

payment_service = PaymentService()