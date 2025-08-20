from datetime import date
from typing import List,Dict
from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchStorageDTO, RideFKsDTO
from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO


class RideSearchStorageInterface(ABC):
    @abstractmethod
    def fetch_rides_by_route_and_date(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
    ) -> List[RideSearchStorageDTO]:
        pass

    @abstractmethod
    def filter_ride_ids_by_vehicle_category(self, ride_ids: List[int], category: str | None) -> List[int]:
        pass


    def get_user_vehicle_by_id(self, user_vehicle_id: int) -> UserVehicleDetailDTO:
        pass

    def get_owner_user_ids_for_rides(self, ride_ids: List[int]) -> Dict[int, str]:
        pass


    def get_user_vehicles_for_rides(self, ride_ids: List[int]) -> dict[int, UserVehicleDetailDTO]:
        pass

