# ridebooking/interactors/create_booking_interactor.py
from ridebooking.interactors.storage_interfaces.booking_storage_interface import BookingCreateStorageInterface
from ridebooking.interactors.presenter_interfaces.booking_presenter_interface import BookingCreatePresenterInterface
from ridebooking.storages.booking_storage_implementation import (
    DuplicateBookingError, RideNotFoundError, SeatsUnavailableError
)

class CreateBookingInteractor:
    def __init__(self, storage: BookingCreateStorageInterface):
        self.storage = storage

    def create_booking(self, *, ride_id: int, passenger_user_id: int, seats_booked: int):
        return self.storage.create_booking(
            ride_id=ride_id, passenger_user_id=passenger_user_id, seats_booked=seats_booked
        )

    def create_booking_wrapper(self, *, ride_id: int, passenger_user_id: int, seats_booked: int,
                               presenter: BookingCreatePresenterInterface):
        # minimal validation (security: [] so we take passenger_user_id from query param)
        if not isinstance(ride_id, int) or ride_id <= 0:
            return presenter.present_invalid_input("'ride_id' must be a positive integer.")
        if not isinstance(passenger_user_id, int) or passenger_user_id <= 0:
            return presenter.present_invalid_input("Query param 'user_id' must be a positive integer.")
        if not isinstance(seats_booked, int) or seats_booked < 1:
            return presenter.present_invalid_input("'seats_booked' must be >= 1.")

        try:
            booking = self.create_booking(
                ride_id=ride_id,
                passenger_user_id=passenger_user_id,
                seats_booked=seats_booked
            )
            return presenter.present_created(booking)
        except DuplicateBookingError:
            return presenter.present_duplicate()
        except RideNotFoundError:
            return presenter.present_ride_not_found()
        except SeatsUnavailableError:
            return presenter.present_seats_unavailable()
