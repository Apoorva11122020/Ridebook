# ridebooking/interactors/presenter_interfaces/update_booking_status_presenter_interface.py
from abc import ABC, abstractmethod
from django.http import HttpResponse

from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO


class UpdateBookingStatusPresenterInterface(ABC):
    @abstractmethod
    def present_success(self, item: BookingItemDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_not_found(self) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_status(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_booking_id(self) -> HttpResponse:
        pass
