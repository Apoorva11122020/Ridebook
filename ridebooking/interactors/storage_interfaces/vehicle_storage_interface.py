from typing import List, Optional
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO


class VehicleStorageInterface:
    def list_vehicles(self) -> List[VehicleDetailDTO]:
        pass

    def create_vehicles(self, name:str,category:str,car_type:Optional[str])->VehicleDetailDTO:
        pass

    def list_user_vehicles(self,user_id:int)->List[UserVehicleDetailDTO]:
        pass

    def create_user_vehicle(self, user_id: int, vehicle_id: int, vehicle_number: str, brand: Optional[str] = None, model: Optional[str] = None,) -> UserVehicleDetailDTO:
        pass

