from typing import Optional
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO, UserVehicleMapDTO
from typing import Iterable, List, Tuple

class VehicleStorageInterface:
    def list_vehicles(self) -> List[VehicleDetailDTO]:
        pass

    def create_vehicles(self, name:str,category:str,car_type:Optional[str])->VehicleDetailDTO:
        pass

    def list_user_vehicles(self,user_id:str)->List[UserVehicleDetailDTO]:
        pass

    def create_user_vehicle(
            self, user_id: str, vehicle_id: int, vehicle_number: str) -> UserVehicleMapDTO:
        pass

    def get_user_vehicle_by_id(self, user_vehicle_id: int) -> UserVehicleDetailDTO:
        pass

    def get_user_vehicle_numbers(
            self, owner_user_ids: Iterable[str], vehicle_ids: Iterable[int]
    ) -> List[UserVehicleMapDTO]:
        pass

