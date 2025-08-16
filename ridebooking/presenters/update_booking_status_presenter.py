
from typing import Any, Dict
from django.http import HttpResponse, JsonResponse
from ridebooking.interactors.presenter_interfaces.update_booking_status_presenter_interface import (
    UpdateBookingStatusPresenterInterface
)
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO

class UpdateBookingStatusPresenter(UpdateBookingStatusPresenterInterface):
    @staticmethod
    def _iso(dt):
        return dt.isoformat() if dt else None

    @staticmethod
    def _user_dict(u: UserDTO) -> Dict[str, Any]:
        return {
            "user_id": u.user_id,
            "name": u.name,
            "email": u.email,
            "created_at": UpdateBookingStatusPresenter._iso(u.created_at),
        }

    @staticmethod
    def _booking_dict(b: BookingItemDTO) -> Dict[str, Any]:
        return {
            "id": b.id,
            "ride_id": b.ride_id,
            "passenger": UpdateBookingStatusPresenter._user_dict(b.passenger_user),
            "seats_booked": b.seats_booked,
            "status": b.status,
            "booked_at": UpdateBookingStatusPresenter._iso(b.booked_at),
            "cancelled_at": UpdateBookingStatusPresenter._iso(b.cancelled_at),
            "cancellation_reason": b.cancellation_reason,
        }

    def present_success(self, item: BookingItemDTO) -> HttpResponse:
        # 200 with updated booking object
        return JsonResponse(self._booking_dict(item), status=200)

    def present_not_found(self) -> HttpResponse:
        return JsonResponse({"success": False, "error": {"code": 404, "message": "Booking not found", "details": None}}, status=404)

    def present_invalid_status(self, message: str) -> HttpResponse:
        return JsonResponse({"success": False, "error": {"code": 400, "message": message, "details": None}}, status=400)

    def present_invalid_booking_id(self) -> HttpResponse:
        return JsonResponse({"success": False, "error": {"code": 400, "message": "Invalid 'booking_id'. Must be a positive integer.", "details": None}}, status=400)
