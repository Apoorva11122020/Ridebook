from django.db import transaction
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist
from typing import List, Any
from ridebooking.interactors.storage_interfaces.booking_storage_interface import BookingCreateStorageInterface
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.booking import Booking
from ridebooking.exceptions.custom_exceptions import DuplicateBookingError, RideNotFoundError, SeatsUnavailableError


class BookingCreateStorageImplementation(BookingCreateStorageInterface):
    def get_ride_by_id(self, ride_id: int) -> Ride:
        try:
            return Ride.objects.select_for_update().get(ride_id=ride_id)
        except ObjectDoesNotExist:
            raise RideNotFoundError()

    def check_duplicate_booking(self, ride_id: int, passenger_user_id: str) -> bool:
        return Booking.objects.filter(ride_id=ride_id, passenger_user_id=passenger_user_id).exists()

    def check_seats_available(self, ride: Ride, seats_booked: int) -> bool:
        return seats_booked > 0 and ride.available_seat >= seats_booked

    def create_booking_record(self, ride_id: int, passenger_user_id: str, seats_booked: int) -> Booking:
        booked_at = timezone.now()
        return Booking.objects.create(
            ride_id=ride_id,
            passenger_user_id=passenger_user_id,
            seats_booked=seats_booked,
            status="pending",
            booked_at=booked_at,
        )

    def update_ride_seats(self, ride: Ride, seats_booked: int) -> None:
        ride.available_seat = ride.available_seat - seats_booked
        ride.save(update_fields=["available_seat"])

    def get_user_by_id(self, user_id: str) -> User:
        return User.objects.get(user_id=user_id)

    def get_booking_by_id(self, booking_id: int) -> Booking:
        return Booking.objects.get(pk=booking_id)

    def list_my_bookings(self, user: Any) -> List[BookingItemDTO]:
        uid = user.pk
        qs = (
            Booking.objects
            .filter(passenger_user_id=uid)
            .select_related("passenger_user", "ride")
            .order_by("-booked_at")
        )

        items: List[BookingItemDTO] = []
        for b in qs:
            u = b.passenger_user
            passenger = UserDTO(
                user_id=u.pk,
                name=u.name,
                email=u.email,
                created_at=u.created_at
            )
            items.append(BookingItemDTO(
                id=b.pk,
                ride_id=b.ride.ride_id,
                passenger_user=passenger,
                seats_booked=b.seats_booked,
                status=b.status,
                booked_at=b.booked_at,
                cancelled_at=b.cancelled_at,
                cancellation_reason=b.cancellation_reason,
            ))
        return items
