# ridebooking/interactors/create_booking_interactor.py
from django.db import transaction
from ridebooking.interactors.storage_interfaces.booking_storage_interface import BookingCreateStorageInterface
from ridebooking.interactors.presenter_interfaces.booking_presenter_interface import BookingCreatePresenterInterface
from ridebooking.storages.booking_storage_implementation import (
    DuplicateBookingError, RideNotFoundError, SeatsUnavailableError
)
from ridebooking.constants.constants import RIDE_ID_MIN_VALUE, SEATS_BOOKED_MIN_VALUE
from ridebooking.constants.exception_messages import (
    BOOKING_RIDE_ID_INVALID_MESSAGE, BOOKING_SEATS_BOOKED_INVALID_MESSAGE
)
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO

class CreateBookingInteractor:
    def __init__(self, storage: BookingCreateStorageInterface):
        self.storage = storage

    def create_booking_wrapper(self, ride_id: int, passenger_user_id: str, seats_booked: int,
                               presenter: BookingCreatePresenterInterface):
        try:
            self._validate_request_body(ride_id=ride_id, seats_booked=seats_booked)
            
            booking = self.create_booking(
                ride_id=ride_id,
                passenger_user_id=passenger_user_id,
                seats_booked=seats_booked
            )
            return presenter.present_created(booking)
        except (ValueError, TypeError) as e:
            return presenter.present_invalid_input(str(e))
        except DuplicateBookingError:
            return presenter.present_duplicate()
        except RideNotFoundError:
            return presenter.present_ride_not_found()
        except SeatsUnavailableError:
            return presenter.present_seats_unavailable()

    @transaction.atomic
    def create_booking(self, ride_id: int, passenger_user_id: str, seats_booked: int) -> BookingItemDTO:
        ride = self.storage.get_ride_by_id(ride_id)
        
        if self.storage.check_duplicate_booking(ride_id, passenger_user_id):
            raise DuplicateBookingError()
        
        if not self.storage.check_seats_available(ride, seats_booked):
            raise SeatsUnavailableError()
        
        booking = self.storage.create_booking_record(ride_id, passenger_user_id, seats_booked)
        self.storage.update_ride_seats(ride, seats_booked)
        
        passenger = self.storage.get_user_by_id(passenger_user_id)
        passenger_dto = UserDTO(
            user_id=passenger.user_id,
            name=passenger.name,
            email=passenger.email,
            created_at=passenger.created_at,
        )
        
        return BookingItemDTO(
            id=booking.pk,
            ride_id=ride_id,
            passenger_user=passenger_dto,
            seats_booked=booking.seats_booked,
            status=booking.status,
            booked_at=booking.booked_at,
            cancelled_at=booking.cancelled_at,
            cancellation_reason=booking.cancellation_reason,
        )

    def _validate_request_body(self, ride_id: int, seats_booked: int) -> None:
        self._validate_ride_id(ride_id)
        self._validate_seats_booked(seats_booked)

    @staticmethod
    def _validate_ride_id(ride_id: int) -> None:
        if not isinstance(ride_id, int) or ride_id < RIDE_ID_MIN_VALUE:
            raise ValueError(BOOKING_RIDE_ID_INVALID_MESSAGE)

    @staticmethod
    def _validate_seats_booked(seats_booked: int) -> None:
        if not isinstance(seats_booked, int) or seats_booked < SEATS_BOOKED_MIN_VALUE:
            raise ValueError(BOOKING_SEATS_BOOKED_INVALID_MESSAGE)
