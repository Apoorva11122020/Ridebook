# ridebooking/storages/update_booking_status_storage_implementation.py
from typing import Optional
from django.utils import timezone
from django.db import transaction
from ridebooking.interactors.storage_interfaces.booking_status_storage_interface import (
    BookingStatusStorageInterface
)
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.models.booking import Booking

class UpdateBookingStatusStorageImplementation(BookingStatusStorageInterface):

    def get_current_status(self, booking_id: int) -> Optional[str]:
        return (
            Booking.objects
            .filter(pk=booking_id)
            .values_list("status", flat=True)
            .first()
        )

    def update_status(
        self,
        booking_id: int,
        new_status: str,
        cancellation_reason: Optional[str]
    ) -> Optional[BookingItemDTO]:
        b = (
            Booking.objects
            .select_related("passenger_user", "ride")
            .filter(pk=booking_id)
            .first()
        )
        if not b:
            return None

        # mutate
        b.status = new_status
        if new_status == "cancelled":
            b.cancelled_at = timezone.now()
            b.cancellation_reason = cancellation_reason or b.cancellation_reason
        else:
            b.cancelled_at = None
            b.cancellation_reason = None

        # persist
        b.save(update_fields=["status", "cancelled_at", "cancellation_reason"])

        # IMPORTANT: get fresh values after DB save
        b.refresh_from_db()

        u = b.passenger_user
        passenger = UserDTO(
            user_id=u.user_id,
            name=u.name,
            email=u.email,
            created_at=u.created_at,
        )

        return BookingItemDTO(
            id=b.pk,
            ride_id=b.ride.ride_id,
            passenger_user=passenger,
            seats_booked=b.seats_booked,
            status=b.status,
            booked_at=b.booked_at,
            cancelled_at=b.cancelled_at,
            cancellation_reason=b.cancellation_reason,
        )
