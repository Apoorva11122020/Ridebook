from typing import Optional

from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface
from ridebooking.exceptions.custom_exceptions import InvalidVehicleDataException
from ridebooking.constants.enum import VehicleCategory, CarType
from ridebooking.constants.exception_messages import (
    VEHICLE_NAME_REQUIRED_MESSAGE, VEHICLE_CATEGORY_INVALID_MESSAGE,
    VEHICLE_CAR_TYPE_INVALID_MESSAGE, VEHICLE_CAR_TYPE_NULL_MESSAGE
)


class CreateVehicleInteractor:
    def __init__(self, vehicle_storage: VehicleStorageInterface):
        self.vehicle_storage = vehicle_storage

    def create_vehicle_wrapper(
        self, name: str, category: str, car_type: Optional[str],
        presenter: VehiclePresenterInterface):
        try:
            vehicle = self.create_vehicle(
                name=name, category=category, car_type=car_type)
            return presenter.present_vehicle_created(vehicle)
        except InvalidVehicleDataException as e:
            return presenter.present_invalid_input(str(e))

    def create_vehicle(
            self, name: str, category: str, car_type: Optional[str]) -> VehicleDetailDTO:
        self._validate_request_body(name=name, category=category, car_type=car_type)

        normalized_car_type = car_type if category == VehicleCategory.CAR.value else None
        vehicle_dto = self.vehicle_storage.create_vehicles(
            name=name, category=category, car_type=normalized_car_type)

        return vehicle_dto

    def _validate_request_body(
            self, name: str, category: str, car_type: Optional[str]) -> None:
        self._validate_name(name)
        self._validate_category(category)
        self._validate_car_type(category, car_type)

    @staticmethod
    def _validate_name(name: str) -> None:
        if not name or not isinstance(name, str):
            raise InvalidVehicleDataException(VEHICLE_NAME_REQUIRED_MESSAGE)

    @staticmethod
    def _validate_category(category: str) -> None:
        allowed_categories = {category.value for category in VehicleCategory}
        if category not in allowed_categories:
            raise InvalidVehicleDataException(VEHICLE_CATEGORY_INVALID_MESSAGE)

    @staticmethod
    def _validate_car_type(category: str, car_type: Optional[str]) -> None:
        if category == VehicleCategory.CAR.value:
            allowed_car_types = {car_type.value for car_type in CarType}
            if car_type not in allowed_car_types:
                raise InvalidVehicleDataException(VEHICLE_CAR_TYPE_INVALID_MESSAGE)
        else:
            if car_type is not None:
                raise InvalidVehicleDataException(VEHICLE_CAR_TYPE_NULL_MESSAGE)

