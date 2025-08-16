from typing import List
from ridebooking.interactors.presenter_interfaces.ride_bookings_presenter_interface import RideBookingsPresenterInterface
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.storage_interfaces.ride_booking_storage_interface import RideBookingStorageInterface


class ListRideBookingsInteractor:
    def __init__(self, storage: RideBookingStorageInterface):
        self.storage = storage

    @staticmethod
    def _valid_id(v) -> bool:
        return isinstance(v, int) and v > 0

    def list_ride_bookings(self, ride_id: int) -> List[BookingItemDTO]:
        return self.storage.list_bookings_for_ride(ride_id=ride_id)

    def list_ride_bookings_wrapper(self, ride_id: int, presenter: RideBookingsPresenterInterface):
        if not self._valid_id(ride_id):
            return presenter.present_invalid_ride_id()
        items = self.list_ride_bookings(ride_id=ride_id)
        return presenter.present_list(items)
