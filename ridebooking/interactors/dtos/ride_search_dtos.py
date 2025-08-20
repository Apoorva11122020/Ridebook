
from typing import Dict
from dataclasses import dataclass
from datetime import datetime

@dataclass
class RiderInfoDTO:
    name: str
    rating: float | None

@dataclass
class VehicleInfoDTO:
    category: str
    car_type: str | None
    vehicle_number: str | None

@dataclass
class RideSearchItemDTO:
    ride_id: int
    from_location: str
    to_location: str
    departure_datetime: datetime
    price_per_seat: str
    available_seats: int
    rider: RiderInfoDTO
    vehicle: VehicleInfoDTO

@dataclass
class RidePreferencesDTO:
    ride_id: int
    preferences: Dict[str, bool]

@dataclass
class RideSearchStorageDTO:
    ride_id: int
    from_location: str
    to_location: str
    departure_datetime: datetime
    expected_arrival_time: datetime
    price_per_seat: str
    available_seats: int
    special_instructions: str | None

@dataclass
class RideFKsDTO:
    ride_id: int
    rider_user_id: str
    user_vehicle_id: int