class InputValidator:
    @staticmethod
    def validate_phone_number(phone: str) -> str:
        if not phone or len(phone) < 10:
            raise ValueError("Invalid phone number")
        return phone
    
    @staticmethod
    def validate_coordinates(lat: float, lng: float):
        if not (-90 <= lat <= 90) or not (-180 <= lng <= 180):
            raise ValueError("Invalid coordinates")

input_validator = InputValidator()