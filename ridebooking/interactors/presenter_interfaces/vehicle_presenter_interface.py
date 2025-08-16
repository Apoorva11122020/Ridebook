from abc import ABC, abstractmethod
from typing import List
from django.http import HttpResponse
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO,UserVehicleDetailDTO

class VehiclePresenterInterface(ABC):
    @abstractmethod
    def present_vehicles(self,vehicles:List[VehicleDetailDTO])->HttpResponse:
        pass

    @abstractmethod
    def present_vehicle_created(self,vehicle:VehicleDetailDTO)->HttpResponse:
        pass

    @abstractmethod
    def present_invalid_input(self,message:str)->HttpResponse:
        pass

    @abstractmethod
    def present_user_vehicles(self, items: List[UserVehicleDetailDTO]) -> HttpResponse:
        pass

    @abstractmethod
    def present_user_vehicle_created(self, item: UserVehicleDetailDTO) -> HttpResponse:
        pass



