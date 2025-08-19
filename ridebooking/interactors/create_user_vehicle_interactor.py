from django.http import HttpResponse

from ridebooking.constants.constants import VEHICLE_ID_MIN_VALUE
from ridebooking.constants.exception_messages import (
    USER_VEHICLE_ID_INVALID_MESSAGE, USER_VEHICLE_NUMBER_REQUIRED_MESSAGE
)
from ridebooking.exceptions.custom_exceptions import (
    InvalidUserVehicleDataException,
    InvalidVehicleIdException,
    DuplicateVehicleNumberException,
)
from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO, \
    UserVehicleMapDTO
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import \
    VehiclePresenterInterface
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import \
    VehicleStorageInterface


class CreateUserVehicleInteractor:
    def __init__(self, storage: VehicleStorageInterface):
        self.storage = storage

    def create_user_vehicle_wrapper(
        self, user_id: str, vehicle_id: int,
        vehicle_number: str, presenter: VehiclePresenterInterface,
    ) -> HttpResponse:
        try:
            item = self.create_user_vehicle(
                user_id=user_id, vehicle_id=vehicle_id,
                vehicle_number=vehicle_number)
            return presenter.present_user_vehicle_created(item)
        except (InvalidUserVehicleDataException, InvalidVehicleIdException, DuplicateVehicleNumberException) as e:
            return presenter.present_invalid_input(str(e))

    def create_user_vehicle(
        self, user_id: str, vehicle_id: int,
        vehicle_number: str ) -> UserVehicleMapDTO:
        self._validate_request_body(vehicle_id=vehicle_id, vehicle_number=vehicle_number)

        return self.storage.create_user_vehicle(
            user_id=user_id,
            vehicle_id=vehicle_id,
            vehicle_number=vehicle_number,
        )

    def _validate_request_body(self, vehicle_id: int, vehicle_number: str) -> None:
        self._validate_vehicle_id(vehicle_id)
        self._validate_vehicle_number(vehicle_number)

    @staticmethod
    def _validate_vehicle_id(vehicle_id: int) -> None:
        if not isinstance(vehicle_id, int) or vehicle_id < VEHICLE_ID_MIN_VALUE:
            raise InvalidUserVehicleDataException(USER_VEHICLE_ID_INVALID_MESSAGE)

    @staticmethod
    def _validate_vehicle_number(vehicle_number: str) -> None:
        if not vehicle_number or not isinstance(vehicle_number, str):
            raise InvalidUserVehicleDataException(USER_VEHICLE_NUMBER_REQUIRED_MESSAGE)
