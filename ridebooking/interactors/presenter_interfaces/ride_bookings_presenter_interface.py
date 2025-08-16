from typing import List, Protocol

from django.http import HttpResponse
from rest_framework.response import Response
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO


class RideBookingsPresenterInterface(Protocol):
    def present_list(self, items: List[BookingItemDTO]) -> HttpResponse:
        pass

    def present_invalid_ride_id(self) -> HttpResponse:
        pass
