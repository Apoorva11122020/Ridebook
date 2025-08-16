from abc import ABC, abstractmethod

from django.http import HttpResponse

from ridebooking.interactors.dtos.booking_list_dtos import GroupedBookingsDTO

class BookingListPresenterInterface(ABC):
    @abstractmethod
    def present_grouped(self, grouped: GroupedBookingsDTO)-> HttpResponse:
        pass
    @abstractmethod
    def present_unauthorized(self)-> HttpResponse:
        pass
