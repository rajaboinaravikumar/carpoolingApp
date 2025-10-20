class GeocodingService:
    async def calculate_distance_matrix(self, origin_lat: float, origin_lng: float, dest_lat: float, dest_lng: float):
        return {
            "distance_km": 15.5,
            "duration_mins": 30
        }

geocoding_service = GeocodingService()