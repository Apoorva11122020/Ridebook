from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.booking_list_dtos import  BookingItemDTO
from typing import List

class RideBookingStorageInterface(ABC):
    @abstractmethod
    def list_bookings_for_ride(self, ride_id: int) -> List[BookingItemDTO]:
        pass