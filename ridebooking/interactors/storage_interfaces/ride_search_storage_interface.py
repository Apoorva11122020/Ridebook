from datetime import date
from typing import List, Optional
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchItemDTO
from ridebooking.interactors.dtos.ride_dtos import RideDTO
from abc import ABC, abstractmethod

class RideSearchStorageInterface(ABC):
    @abstractmethod
    def search_rides(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
        vehicle_category: Optional[str],
        preferences: list[str],
    ) -> List[RideSearchItemDTO]:
        pass



