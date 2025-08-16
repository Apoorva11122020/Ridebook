# ridebooking/presenters/booking_create_presenter.py
from typing import Any, Dict
from rest_framework.response import Response
from rest_framework import status

from ridebooking.interactors.presenter_interfaces.booking_presenter_interface import BookingCreatePresenterInterface
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO

class BookingCreatePresenter(BookingCreatePresenterInterface):
    @staticmethod
    def _user(u) -> Dict[str, Any]:
        return {
            "user_id": u.user_id,
            "name": u.name,
            "email": u.email,
            "created_at": u.created_at.isoformat() if u.created_at else None,
        }

    def present_created(self, booking: BookingItemDTO) -> Response:
        payload = {
            "id": booking.id,
            "ride_id": booking.ride_id,
            "passenger": self._user(booking.passenger_user),
            "seats_booked": booking.seats_booked,
            "status": booking.status,
            "booked_at": booking.booked_at.isoformat() if booking.booked_at else None,
            "cancelled_at": booking.cancelled_at.isoformat() if booking.cancelled_at else None,
            "cancellation_reason": booking.cancellation_reason,
        }
        return Response(payload, status=status.HTTP_201_CREATED)

    def present_invalid_input(self, message: str) -> Response:
        return Response({"success": False, "error": {"code": 400, "message": message, "details": None}},
                        status=status.HTTP_400_BAD_REQUEST)

    def present_duplicate(self) -> Response:
        return Response({"success": False, "error": {"code": 409, "message": "Duplicate booking.", "details": None}},
                        status=status.HTTP_409_CONFLICT)

    def present_ride_not_found(self) -> Response:
        return Response({"success": False, "error": {"code": 400, "message": "Invalid ride_id.", "details": None}},
                        status=status.HTTP_400_BAD_REQUEST)

    def present_seats_unavailable(self) -> Response:
        return Response({"success": False, "error": {"code": 400, "message": "Seats unavailable.", "details": None}},
                        status=status.HTTP_400_BAD_REQUEST)
