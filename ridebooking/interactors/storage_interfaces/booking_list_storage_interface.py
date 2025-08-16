from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.booking_list_dtos import GroupedBookingsDTO, BookingItemDTO
from typing import List

class BookingListStorageInterface(ABC):
    @abstractmethod
    def get_grouped_bookings(self, passenger_user_id: int) -> GroupedBookingsDTO:
        pass



