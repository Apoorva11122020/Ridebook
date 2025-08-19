# ridebooking/interactors/get_bookings_by_status_interactor.py
from django.http import HttpResponse

from ridebooking.interactors.storage_interfaces.booking_list_storage_interface import BookingListStorageInterface
from ridebooking.interactors.presenter_interfaces.booking_list_presenter_interface import BookingListPresenterInterface


class GetBookingsByStatusInteractor:
    def __init__(self, storage: BookingListStorageInterface):
        self.storage = storage


    def get_grouped_bookings_wrapper(self, user_id: str, presenter: BookingListPresenterInterface)->HttpResponse:
        grouped = self.storage.get_grouped_bookings(passenger_user_id=user_id)
        return presenter.present_grouped(grouped)
