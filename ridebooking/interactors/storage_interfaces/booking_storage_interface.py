# ridebooking/interactors/storage_interfaces/booking_create_storage_interface.py
from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO

class BookingCreateStorageInterface(ABC):
    @abstractmethod
    def create_booking(self, *, ride_id: int, passenger_user_id: int, seats_booked: int) -> BookingItemDTO:
        pass
