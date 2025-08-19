from django.http import JsonResponse, HttpResponse
from typing import Any, Dict, List
from uuid import UUID
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.interactors.presenter_interfaces.my_bookings_presenter_interface import\
    MyBookingsPresenterInterface


class MyBookingsPresenter(MyBookingsPresenterInterface):

    @staticmethod
    def _user_dict(u: UserDTO) -> Dict[str, Any]:
        return {
            "user_id": str(u.user_id) if isinstance(u.user_id, UUID) else u.user_id,
            "name": u.name,
            "email": u.email,
            "created_at": u.created_at,
        }

    @staticmethod
    def _booking_dict(it: BookingItemDTO) -> Dict[str, Any]:
        passenger=it.passenger_user
        return {
            "id": it.id,
            "ride_id": it.ride_id,
            "passenger": {
                "user_id": passenger.user_id,
                "name": passenger.name,
                "email": passenger.email,
                "created_at": passenger.created_at,
            },  # ← key line
            "seats_booked": it.seats_booked,
            "status": it.status,
            "booked_at": it.booked_at,
            "cancelled_at": it.cancelled_at,
            "cancellation_reason": it.cancellation_reason,
        }

    def present_list(self, items: List[BookingItemDTO]) -> HttpResponse:
        payload = [self._booking_dict(it) for it in items]
        return JsonResponse(payload, safe=False, status=200)

    def present_unauthenticated(self) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 401, "message": "Authentication required"}},
            status=401,
        )
