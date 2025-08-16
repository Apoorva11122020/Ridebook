from typing import List
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.interactors.storage_interfaces.ride_booking_storage_interface import RideBookingStorageInterface
from ridebooking.models.booking import Booking


class RideBookingsStorageImplementation(RideBookingStorageInterface):

    def list_bookings_for_ride(self, ride_id: int) -> List[BookingItemDTO]:
        # 1) normalize ride_id (handles list/tuple/str)
        if isinstance(ride_id, (list, tuple)):
            ride_id = ride_id[0] if ride_id else None
        try:
            ride_id = int(ride_id)
        except (TypeError, ValueError):
            return []

        qs = (
            Booking.objects
            .select_related("passenger_user")
            .filter(ride_id=ride_id)
            .order_by("-booked_at")
        )

        items: List[BookingItemDTO] = []
        for bk in qs:
            u = bk.passenger_user
            passenger = UserDTO(
                user_id=u.user_id,
                name=u.name,
                email=u.email,
                created_at=u.created_at,
            )
            items.append(
                BookingItemDTO(
                    id=bk.pk,
                    ride_id=bk.ride.pk,
                    passenger_user=passenger,
                    seats_booked=bk.seats_booked,
                    status=bk.status,
                    booked_at=bk.booked_at,
                    cancelled_at=bk.cancelled_at,
                    cancellation_reason=bk.cancellation_reason,
                )
            )
        return items


