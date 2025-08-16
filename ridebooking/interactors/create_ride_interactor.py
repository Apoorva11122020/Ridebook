from typing import List, Dict, Optional
from datetime import datetime
from django.http import HttpResponse

from ridebooking.interactors.storage_interfaces.ride_storage_interface import RideStorageInterface
from ridebooking.interactors.presenter_interfaces.ride_presenter_interface import RidePresenterInterface
from ridebooking.interactors.dtos.ride_dtos import RideDTO
from ridebooking.exceptions.custom_exceptions import (
    InvalidRideDataException,
    UserDoesNotOwnVehicleException,
    InvalidVehicleNumberException,
)

_ALLOWED_PREFS = {"smoking", "music", "pets", "ac"}

class CreateRideInteractor:
    def __init__(self, storage: RideStorageInterface):
        self.storage = storage

    def create_ride_wrapper(
        self,
        user_id: int,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat,                           # number in request; pass as string to storage
        available_seats: int,
        preferences_list: List[str],
        vehicle_name: str,
        vehicle_category: str,
        vehicle_car_type: str,
        vehicle_number: str,
        presenter: RidePresenterInterface,
        special_instructions: Optional[str] = None,
    ) -> HttpResponse:
        try:
            # minimal validations (match your req contract)
            if not isinstance(user_id, int) or user_id <= 0:
                raise InvalidRideDataException("Query param 'user_id' must be a positive integer.")
            if not from_location or not to_location:
                raise InvalidRideDataException("'from_location' and 'to_location' are required.")
            if departure_datetime is None or expected_arrival_time is None:
                raise InvalidRideDataException(
                    "Both 'departure_datetime' and 'expected_arrival_time' must be valid date-time strings."
                )
            if expected_arrival_time <= departure_datetime:
                raise InvalidRideDataException("'expected_arrival_time' must be after 'departure_datetime'.")
            if not isinstance(available_seats, int) or available_seats < 1:
                raise InvalidRideDataException("'available_seats' must be >= 1.")
            try:
                if float(str(price_per_seat)) < 0:
                    raise InvalidRideDataException("'price_per_seat' must be >= 0.")
            except (TypeError, ValueError):
                raise InvalidRideDataException("'price_per_seat' must be a number.")

            # preferences list[str] -> object of booleans in response
            prefs: Dict[str, bool] = {k: False for k in _ALLOWED_PREFS}
            for p in preferences_list or []:
                if isinstance(p, str) and p in _ALLOWED_PREFS:
                    prefs[p] = True

            # Persist and build DTO via storage (also enforces vehicle ownership)
            ride: RideDTO = self.storage.create_ride(
                rider_user_id=user_id,
                from_location=from_location.strip(),
                to_location=to_location.strip(),
                departure_datetime=departure_datetime,
                expected_arrival_time=expected_arrival_time,
                price_per_seat=str(price_per_seat),
                available_seats=available_seats,
                special_instructions=special_instructions,
                vehicle_number=vehicle_number,
                preferences=prefs,
            )

            # 201 success body is shaped by presenter
            return presenter.present_ride_created(ride)

        except InvalidRideDataException as e:
            return presenter.present_invalid_input(str(e))      # 400
        except UserDoesNotOwnVehicleException as e:
            return presenter.present_forbidden(str(e))          # 403
        except InvalidVehicleNumberException as e:
            return presenter.present_invalid_input(str(e))
