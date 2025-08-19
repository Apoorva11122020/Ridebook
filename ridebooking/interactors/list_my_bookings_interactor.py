# ridebooking/interactors/list_my_bookings_interactor.py
from typing import List
from ridebooking.interactors.storage_interfaces.booking_storage_interface import BookingCreateStorageInterface
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.presenters.my_bookings_presenter import MyBookingsPresenter


class ListMyBookingsInteractor:
    def __init__(self, storage: BookingCreateStorageInterface):
        self.storage = storage

    def list_my_bookings_wrapper(self, user, presenter:MyBookingsPresenter):
        if user is None or not getattr(user, "is_authenticated", False):
            return presenter.present_unauthenticated()  # use a generic 401
        items: List[BookingItemDTO] = self.storage.list_my_bookings(user=user)
        return presenter.present_list(items)
