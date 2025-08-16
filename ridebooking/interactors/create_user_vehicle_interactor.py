from typing import Optional
from django.http import HttpResponse
from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface
from ridebooking.exceptions.custom_exceptions import (
    InvalidUserVehicleDataException,
    InvalidVehicleIdException,
    DuplicateVehicleNumberException,
)

class CreateUserVehicleInteractor:
    def __init__(self, storage: VehicleStorageInterface):
        self.storage = storage

    def create_user_vehicle_wrapper(
        self,
        user_id: int,
        vehicle_id: int,
        vehicle_number: str,
        presenter: VehiclePresenterInterface,
        brand: Optional[str] = None,
        model: Optional[str] = None,
    ) -> HttpResponse:
        try:
            item = self.create_user_vehicle(
                user_id=user_id,
                vehicle_id=vehicle_id,
                vehicle_number=vehicle_number,
                brand=brand,
                model=model,
            )
            return presenter.present_user_vehicle_created(item)
        except (InvalidUserVehicleDataException, InvalidVehicleIdException, DuplicateVehicleNumberException) as e:
            return presenter.present_invalid_input(str(e))

    def create_user_vehicle(
        self,
        user_id: int,
        vehicle_id: int,
        vehicle_number: str,
        brand: Optional[str] = None,
        model: Optional[str] = None,
    ) -> UserVehicleDetailDTO:
        if not isinstance(user_id, int) or user_id <= 0:
            raise InvalidUserVehicleDataException("Query param 'user_id' must be a positive integer.")
        if not isinstance(vehicle_id, int) or vehicle_id <= 0:
            raise InvalidUserVehicleDataException("Field 'vehicle_id' must be a positive integer.")
        if not vehicle_number or not isinstance(vehicle_number, str):
            raise InvalidUserVehicleDataException("Field 'vehicle_number' is required and must be a non-empty string.")
        # brand/model optional; no DB columns right now

        return self.storage.create_user_vehicle(
            user_id=user_id,
            vehicle_id=vehicle_id,
            vehicle_number=vehicle_number.strip(),
            brand=brand,
            model=model,
        )
