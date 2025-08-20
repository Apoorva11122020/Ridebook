from typing import Optional, Dict, List
from datetime import datetime
from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO
from dataclasses import dataclass


@dataclass
class RiderDTO:
    user_id: str
    name: str
    email: str
    created_at: datetime

@dataclass
class RideDTO:
    ride_id: int
    rider: RiderDTO
    from_location: str
    to_location: str
    departure_datetime: datetime
    expected_arrival_time: datetime
    price_per_seat: str
    available_seats: int
    special_instructions: Optional[str]
    vehicle: UserVehicleDetailDTO
    preferences: Dict[str, bool]


@dataclass
class CreateRideParametersDTO:
    user_id: str
    from_location: str
    to_location: str
    departure_datetime: datetime
    expected_arrival_time: datetime
    price_per_seat: float
    available_seats: int
    preferences_list: List[str]
    user_vehicle_id: int
    special_instructions: str

class RideParametersDTO:
    # Check what fields are actually defined here
    ride_id: int
    from_location: str
    to_location: str
    departure_datetime: datetime
    expected_arrival_time: datetime
    price_per_seat: str
    available_seats: int  # Note: this might be 'available_seats' not 'available_seat'
    special_instructions: Optional[str]

