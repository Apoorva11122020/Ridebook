from typing import Optional
from abc import ABC, abstractmethod

from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO


class BookingStatusStorageInterface(ABC):

    @abstractmethod
    def get_current_status(self, booking_id: int) -> Optional[str]:
        pass

    @abstractmethod
    def update_status(
            self,
            booking_id: int,
            new_status: str,
            cancellation_reason: Optional[str]
    ) -> Optional[BookingItemDTO]:
        pass