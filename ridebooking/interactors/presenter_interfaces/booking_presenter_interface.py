# ridebooking/interactors/presenter_interfaces/booking_create_presenter_interface.py
from abc import ABC, abstractmethod

from django.http import HttpResponse
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO

class BookingCreatePresenterInterface(ABC):
    @abstractmethod
    def present_created(self, booking: BookingItemDTO) -> HttpResponse:
        pass
    @abstractmethod
    def present_invalid_input(self, message: str) ->HttpResponse:
        pass
    @abstractmethod
    def present_duplicate(self) -> HttpResponse:
        pass
    @abstractmethod
    def present_ride_not_found(self) ->HttpResponse:
        pass
    @abstractmethod
    def present_seats_unavailable(self) -> HttpResponse:
        pass
