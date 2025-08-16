from typing import Optional
from django.http import HttpResponse

from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface
from ridebooking.exceptions.custom_exceptions import InvalidVehicleDataException


_ALLOWED_CATEGORIES={"car","auto"}
_ALLOWED_CARTYPES={"sedan","suv"}

class CreateVehicleInteractor:
    def __init__(self,vehicle_storage:VehicleStorageInterface):
        self.vehicle_storage=vehicle_storage

    def create_vehicle_wrapper(self,name:str,category:str,car_type:Optional[str],presenter:VehiclePresenterInterface):
        try:
            vehicle=self.create_vehicle(name=name,
                                        category=category,
                                        car_type=car_type
                                        )
            return presenter.present_vehicle_created(vehicle)
        except InvalidVehicleDataException as e:
            return presenter.present_invalid_input(str(e))





    def create_vehicle(self,name: str, category: str, car_type: Optional[str]) -> VehicleDetailDTO:
        if not name or not isinstance(name,str):
            raise InvalidVehicleDataException("Field 'name' is required and must be non-empty.")

        if category not in _ALLOWED_CATEGORIES:
            raise InvalidVehicleDataException("Field 'category' must be one of 'car', 'auto'.")
        if category=="car":
            if car_type not in _ALLOWED_CARTYPES:
                raise InvalidVehicleDataException("Field 'car_type' must be one of 'sedan', 'suv'.")

        else:
            if car_type is not None:
                raise InvalidVehicleDataException("Field 'car_type',must be null when category is 'auto'.")

        normalized_car_type=car_type if category=="car" else None
        vechile_dto= self.vehicle_storage.create_vehicles(
            name=name,
            category=category,
            car_type=normalized_car_type
        )
        print("vechile_dto-------------------------------------------------",vechile_dto.id,vechile_dto.name)
        return vechile_dto

