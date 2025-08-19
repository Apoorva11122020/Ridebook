# ridebooking/presenters/my_bookings_presenter_interface.py
from abc import abstractmethod, ABC

from django.http import HttpResponse
from typing import List
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO

class MyBookingsPresenterInterface(ABC):

    @abstractmethod
    def present_list(self, items: List[BookingItemDTO]) -> HttpResponse:
        pass

    @abstractmethod
    def present_unauthenticated(self) -> HttpResponse:
        pass
