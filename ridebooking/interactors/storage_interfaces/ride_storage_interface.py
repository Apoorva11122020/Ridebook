from datetime import datetime
from typing import List, Dict, Optional
from ridebooking.interactors.dtos.ride_dtos import RideDTO

class RideStorageInterface:
    def create_ride(
        self,
        rider_user_id: int,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat: str,
        available_seats: int,
        special_instructions: Optional[str],
        vehicle_number: str,
        preferences: Dict[str, bool],
    ) -> RideDTO:
        pass
