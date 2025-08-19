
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
    rider_user_id: str
    rider_name: str
    rider_email: str
    rider_created_at: datetime
    user_vehicle_id: int
    vehicle_id: int
    vehicle_name: str
    vehicle_category: str
    vehicle_car_type: str | None