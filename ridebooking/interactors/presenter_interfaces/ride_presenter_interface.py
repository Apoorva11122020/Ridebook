from abc import ABC, abstractmethod
from django.http import HttpResponse
from ridebooking.interactors.dtos.ride_dtos import RideDTO

class RidePresenterInterface(ABC):
    @abstractmethod
    def present_ride_created(self, ride: RideDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_input(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_forbidden(self, message: str) -> HttpResponse:
        pass
