from datetime import datetime
from typing import List, Dict

from django.http import HttpResponse

from ridebooking.constants.constants import (
    AVAILABLE_SEATS_MIN_VALUE, PRICE_PER_SEAT_MIN_VALUE,
    USER_VEHICLE_ID_MIN_VALUE
)
from ridebooking.constants.enum import RidePreference
from ridebooking.constants.exception_messages import (
    RIDE_FROM_LOCATION_REQUIRED_MESSAGE, RIDE_DATETIME_REQUIRED_MESSAGE,
    RIDE_ARRIVAL_AFTER_DEPARTURE_MESSAGE, RIDE_AVAILABLE_SEATS_INVALID_MESSAGE,
    RIDE_PRICE_PER_SEAT_INVALID_MESSAGE, RIDE_PRICE_PER_SEAT_NUMBER_MESSAGE,
    RIDE_USER_VEHICLE_ID_INVALID_MESSAGE
)
from ridebooking.exceptions.custom_exceptions import (
    InvalidRideDataException,
    UserDoesNotOwnVehicleException,
    InvalidVehicleNumberException,
)
from ridebooking.interactors.dtos.ride_dtos import RideDTO, RiderDTO, \
    CreateRideParametersDTO
from ridebooking.interactors.presenter_interfaces.ride_presenter_interface import \
    RidePresenterInterface
from ridebooking.interactors.storage_interfaces.ride_storage_interface import \
    RideStorageInterface
from ridebooking.interactors.storage_interfaces.user_storage_interface import \
    UserStorageInterface
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import \
    VehicleStorageInterface


class CreateRideInteractor:
    def __init__(self, ride_storage: RideStorageInterface, vehicle_storage: VehicleStorageInterface, user_storage: UserStorageInterface):
        self.ride_storage = ride_storage
        self.vehicle_storage = vehicle_storage
        self.user_storage = user_storage

    def create_ride_wrapper(
        self, create_ride_parameters: CreateRideParametersDTO,
        presenter: RidePresenterInterface,
    ) -> HttpResponse:
        try:
            ride = self.create_ride(
                create_ride_parameters=create_ride_parameters,
            )
            return presenter.present_ride_created(ride)
        except InvalidRideDataException as e:
            return presenter.present_invalid_input(str(e))
        except UserDoesNotOwnVehicleException as e:
            return presenter.present_forbidden(str(e))
        except InvalidVehicleNumberException as e:
            return presenter.present_invalid_input(str(e))

    def create_ride(
        self,
        create_ride_parameters: CreateRideParametersDTO,
    ) -> RideDTO:
        self._validate_request_body(
            create_ride_parameters=create_ride_parameters)

        user_vehicle_id = create_ride_parameters.user_vehicle_id
        user_vehicle_detail = self.vehicle_storage.get_user_vehicle_by_id(user_vehicle_id)

        user_id = create_ride_parameters.user_id
        user_detail = self.user_storage.get_user_by_id(user_id)

        prefs = self._process_preferences(create_ride_parameters.preferences_list)

        ride_obj = self.ride_storage.create_ride(
            rider_user_id=user_id,
            from_location=create_ride_parameters.from_location.strip(),
            to_location=create_ride_parameters.to_location.strip(),
            departure_datetime=create_ride_parameters.departure_datetime,
            expected_arrival_time=create_ride_parameters.expected_arrival_time,
            price_per_seat=str(create_ride_parameters.price_per_seat),
            available_seats=create_ride_parameters.available_seats,
            special_instructions=create_ride_parameters.special_instructions,
            user_vehicle_id=user_vehicle_id,
        )

        self.ride_storage.create_ride_preferences(
            ride_id=ride_obj.ride_id,
            preferences=prefs,
        )

        rider_dto = RiderDTO(
            user_id=user_detail.user_id,
            name=user_detail.name,
            email=user_detail.email,
            created_at=user_detail.created_at,
        )

        ride_dto = RideDTO(
            ride_id=ride_obj.ride_id,
            rider=rider_dto,
            from_location=ride_obj.from_location,
            to_location=ride_obj.to_location,
            departure_datetime=ride_obj.departure_datetime,
            expected_arrival_time=ride_obj.expected_arrival_time,
            price_per_seat=str(ride_obj.price_per_seat),
            available_seats=ride_obj.available_seat,
            special_instructions=ride_obj.special_instructions,
            vehicle=user_vehicle_detail,
            preferences=prefs,
        )

        return ride_dto

    def _validate_request_body(
        self, create_ride_parameters: CreateRideParametersDTO,
    ) -> None:
        self._validate_locations(
            create_ride_parameters.from_location,
            create_ride_parameters.to_location)

        self._validate_datetimes(
            create_ride_parameters.departure_datetime,
            create_ride_parameters.expected_arrival_time)

        self._validate_available_seats(create_ride_parameters.available_seats)
        self._validate_price_per_seat(create_ride_parameters.price_per_seat)
        self._validate_user_vehicle_id(create_ride_parameters.user_vehicle_id)

    @staticmethod
    def _validate_locations(from_location: str, to_location: str) -> None:
        if not from_location or not to_location:
            raise InvalidRideDataException(RIDE_FROM_LOCATION_REQUIRED_MESSAGE)

    @staticmethod
    def _validate_datetimes(departure_datetime: datetime, expected_arrival_time: datetime) -> None:
        if departure_datetime is None or expected_arrival_time is None:
            raise InvalidRideDataException(RIDE_DATETIME_REQUIRED_MESSAGE)
        if expected_arrival_time <= departure_datetime:
            raise InvalidRideDataException(RIDE_ARRIVAL_AFTER_DEPARTURE_MESSAGE)

    @staticmethod
    def _validate_available_seats(available_seats: int) -> None:
        if not isinstance(available_seats, int) or available_seats < AVAILABLE_SEATS_MIN_VALUE:
            raise InvalidRideDataException(RIDE_AVAILABLE_SEATS_INVALID_MESSAGE)

    @staticmethod
    def _validate_price_per_seat(price_per_seat) -> None:
        try:
            if float(str(price_per_seat)) < PRICE_PER_SEAT_MIN_VALUE:
                raise InvalidRideDataException(RIDE_PRICE_PER_SEAT_INVALID_MESSAGE)
        except (TypeError, ValueError):
            raise InvalidRideDataException(RIDE_PRICE_PER_SEAT_NUMBER_MESSAGE)

    @staticmethod
    def _validate_user_vehicle_id(user_vehicle_id: int) -> None:
        if not isinstance(user_vehicle_id, int) or user_vehicle_id < USER_VEHICLE_ID_MIN_VALUE:
            raise InvalidRideDataException(RIDE_USER_VEHICLE_ID_INVALID_MESSAGE)

    @staticmethod
    def _process_preferences(preferences_list: List[str]) -> Dict[str, bool]:
        allowed_prefs = {pref.value for pref in RidePreference}
        prefs: Dict[str, bool] = {k: False for k in allowed_prefs}
        for p in preferences_list or []:
            if isinstance(p, str) and p in allowed_prefs:
                prefs[p] = True
        return prefs
