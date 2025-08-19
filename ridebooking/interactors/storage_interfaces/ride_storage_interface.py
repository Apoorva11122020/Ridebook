from datetime import datetime
from typing import Dict, Optional
from ridebooking.interactors.dtos.ride_dtos import RideDTO
from abc import ABC, abstractmethod

class RideStorageInterface(ABC):
    @abstractmethod
    def create_ride(
        self,
        rider_user_id: str,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat: str,
        available_seats: int,
        special_instructions: Optional[str],
        user_vehicle_id: int,
    ) -> RideDTO:
        pass

    @abstractmethod
    def create_ride_preferences(
        self,
        ride_id: int,
        preferences: Dict[str, bool],
    ) -> None:
        pass
