from datetime import date
from typing import List
from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchStorageDTO

class RideSearchStorageInterface(ABC):
    @abstractmethod
    def fetch_rides_by_route_and_date(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
    ) -> List[RideSearchStorageDTO]:
        pass



