
from abc import ABC, abstractmethod
from typing import Optional
from ridebooking.interactors.dtos.ride_dtos import RideDTO

class RideDetailStorageInterface(ABC):
    @abstractmethod
    def fetch_ride_detail(self, ride_id: int) -> Optional[RideDTO]:
        pass