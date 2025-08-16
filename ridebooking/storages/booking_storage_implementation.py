
from django.db import transaction
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist

from ridebooking.interactors.storage_interfaces.booking_storage_interface import BookingCreateStorageInterface
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO

from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.booking import Booking
from ridebooking.exceptions.custom_exceptions import DuplicateBookingError,RideNotFoundError,SeatsUnavailableError


class BookingCreateStorageImplementation(BookingCreateStorageInterface):
    @transaction.atomic
    def create_booking(self, *, ride_id: int, passenger_user_id: int, seats_booked: int) -> BookingItemDTO:
        # Lock ride row to avoid race on available seats
        try:
            ride = Ride.objects.select_for_update().get(ride_id=ride_id)
        except ObjectDoesNotExist:
            raise RideNotFoundError()

        # Simple duplicate check on (ride, passenger)
        if Booking.objects.filter(ride_id=ride_id, passenger_user_id=passenger_user_id).exists():
            raise DuplicateBookingError()

        # Seats check
        if seats_booked <= 0 or ride.available_seat < seats_booked:
            raise SeatsUnavailableError()

        # Create booking
        booked_at = timezone.now()
        booking = Booking.objects.create(
            ride_id=ride_id,
            passenger_user_id=passenger_user_id,
            seats_booked=seats_booked,
            status="pending",
            booked_at=booked_at,
        )

        # Deduct seats immediately (simple flow)
        ride.available_seat = ride.available_seat - seats_booked
        ride.save(update_fields=["available_seat"])

        # Build DTO
        passenger: User = User.objects.get(user_id=passenger_user_id)
        passenger_dto = UserDTO(
            user_id=passenger.user_id,
            name=passenger.name,
            email=passenger.email,
            created_at=passenger.created_at,
        )

        return BookingItemDTO(
            id=booking.pk,
            ride_id=ride_id,
            passenger_user=passenger_dto,
            seats_booked=booking.seats_booked,
            status=booking.status,
            booked_at=booking.booked_at,
            cancelled_at=booking.cancelled_at,
            cancellation_reason=booking.cancellation_reason,
        )
