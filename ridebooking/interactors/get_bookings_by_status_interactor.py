# ridebooking/interactors/get_bookings_by_status_interactor.py
from django.http import HttpResponse

from ridebooking.interactors.storage_interfaces.booking_list_storage_interface import BookingListStorageInterface
from ridebooking.interactors.presenter_interfaces.booking_list_presenter_interface import BookingListPresenterInterface


class GetBookingsByStatusInteractor:
    def __init__(self, storage: BookingListStorageInterface):
        self.storage = storage

    @staticmethod
    def _valid(v) -> bool:
        return isinstance(v, int) and v > 0

    def get_grouped_bookings_wrapper(self, user_id: int, presenter: BookingListPresenterInterface)->HttpResponse:
        if not self._valid(user_id):
            return presenter.present_unauthorized()
        grouped = self.storage.get_grouped_bookings(passenger_user_id=user_id)
        return presenter.present_grouped(grouped)
