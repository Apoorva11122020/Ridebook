from typing import Optional, Dict
from datetime import datetime
from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO

class RiderDTO:
    def __init__(self, user_id: int, name: str, email: str, created_at: datetime):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.created_at = created_at

class RideDTO:
    def __init__(
        self,
        ride_id: int,
        rider: RiderDTO,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat: str,
        available_seats: int,
        special_instructions: Optional[str],
        vehicle: UserVehicleDetailDTO,  # nested per spec
        preferences: Dict[str, bool],   # {"smoking": False, "music": True, ...}
    ):
        self.ride_id = ride_id
        self.rider = rider
        self.from_location = from_location
        self.to_location = to_location
        self.departure_datetime = departure_datetime
        self.expected_arrival_time = expected_arrival_time
        self.price_per_seat = price_per_seat
        self.available_seats = available_seats
        self.special_instructions = special_instructions
        self.vehicle = vehicle
        self.preferences = preferences