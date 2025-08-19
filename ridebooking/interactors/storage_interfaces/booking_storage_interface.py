# ridebooking/interactors/storage_interfaces/booking_create_storage_interface.py
from abc import ABC, abstractmethod
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from typing import List, Any
from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.booking import Booking

class BookingCreateStorageInterface(ABC):
    @abstractmethod
    def get_ride_by_id(self, ride_id: int) -> Ride:
        pass

    @abstractmethod
    def check_duplicate_booking(self, ride_id: int, passenger_user_id: str) -> bool:
        pass

    @abstractmethod
    def check_seats_available(self, ride: Ride, seats_booked: int) -> bool:
        pass

    @abstractmethod
    def create_booking_record(self, ride_id: int, passenger_user_id: str, seats_booked: int) -> Booking:
        pass

    @abstractmethod
    def update_ride_seats(self, ride: Ride, seats_booked: int) -> None:
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: str) -> User:
        pass

    @abstractmethod
    def get_booking_by_id(self, booking_id: int) -> Booking:
        pass

    @abstractmethod
    def list_my_bookings(self, user: Any) -> List[BookingItemDTO]:
        pass
