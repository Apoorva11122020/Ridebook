from ridebooking.interactors.storage_interfaces.booking_list_storage_interface import BookingListStorageInterface
from ridebooking.interactors.dtos.booking_list_dtos import (
    GroupedBookingsDTO, BookingItemDTO
)
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.models.booking import Booking

_ALLOWED = ("pending", "confirmed", "cancelled", "declined")

class BookingListStorageImplementation(BookingListStorageInterface):
    def get_grouped_bookings(self, passenger_user_id: int) -> GroupedBookingsDTO:
        qs = (Booking.objects
              .select_related("passenger_user", "ride")
              .filter(passenger_user_id=passenger_user_id))

        def _to_item(b: Booking) -> BookingItemDTO:
            u = b.passenger_user
            passenger = UserDTO(  # ← no trailing comma on THIS line
                user_id=u.user_id,
                name=u.name,
                email=u.email,
                created_at=u.created_at,
            )
            return BookingItemDTO(
                id=b.pk,
                ride_id=b.ride.ride_id,  # FK_id exists automatically
                passenger_user=passenger,  # ← pass the object, not a tuple
                seats_booked=b.seats_booked,
                status=b.status,
                booked_at=b.booked_at,
                cancelled_at=b.cancelled_at,
                cancellation_reason=b.cancellation_reason,
            )

        pending   = [_to_item(b) for b in qs.filter(status="pending")]
        confirmed = [_to_item(b) for b in qs.filter(status="confirmed")]
        cancelled = [_to_item(b) for b in qs.filter(status="cancelled")]
        declined  = [_to_item(b) for b in qs.filter(status="declined")]

        return GroupedBookingsDTO(
            pending=pending,
            confirmed=confirmed,
            cancelled=cancelled,
            declined=declined,
        )



