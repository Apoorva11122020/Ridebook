from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.ride_dtos import RideDTO

class RideDetailPresenterInterface(ABC):
    @abstractmethod
    def present_ride(self, ride: RideDTO):
        pass

    @abstractmethod
    def present_not_found(self):
        pass

    @abstractmethod
    def present_invalid_ride_id(self):
        pass