from abc import ABC, abstractmethod

from django.http import HttpResponse

from ridebooking.interactors.dtos.ride_dtos import RideDTO

class RideDetailPresenterInterface(ABC):
    @abstractmethod
    def present_ride(self, ride: RideDTO)->HttpResponse:
        pass

    @abstractmethod
    def present_not_found(self)->HttpResponse:
        pass

    @abstractmethod
    def present_invalid_ride_id(self)->HttpResponse:
        pass