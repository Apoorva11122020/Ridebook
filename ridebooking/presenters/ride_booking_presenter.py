# ridebooking/presenters/ride_bookings_presenter.py
from typing import Any, Dict, List
from django.http import JsonResponse, HttpResponse
from ridebooking.interactors.presenter_interfaces.ride_bookings_presenter_interface import (
    RideBookingsPresenterInterface,
)
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.dtos.user_dto import UserDTO


class RideBookingsPresenter(RideBookingsPresenterInterface):

    @staticmethod
    def _as_int(v) -> int | None:
        if isinstance(v, (list, tuple)):
            v = v[0] if v else None
        return int(v) if v is not None else None

    @staticmethod
    def _iso(dt) -> str | None:
        return dt.isoformat() if dt else None

    @staticmethod
    def _user_dict(user: UserDTO) -> Dict[str, Any]:
        return {
            "user_id": RideBookingsPresenter._as_int(user.user_id),
            "name": user.name,
            "email": user.email,
            "created_at": RideBookingsPresenter._iso(user.created_at),
        }

    @staticmethod
    def _booking_dict(item: BookingItemDTO) -> Dict[str, Any]:
        return {
            "id": RideBookingsPresenter._as_int(item.id),
            "ride_id": RideBookingsPresenter._as_int(item.ride_id),
            "passenger": RideBookingsPresenter._user_dict(item.passenger_user),
            "seats_booked": RideBookingsPresenter._as_int(item.seats_booked),
            "status": item.status,
            "booked_at": RideBookingsPresenter._iso(item.booked_at),
            "cancelled_at": RideBookingsPresenter._iso(item.cancelled_at),
            "cancellation_reason": item.cancellation_reason,
        }

    def present_list(self, items: List[BookingItemDTO]) -> HttpResponse:
        payload = [self._booking_dict(it) for it in items]
        # payload is a list -> safe must be False
        return JsonResponse(payload, safe=False, status=200)

    def present_invalid_ride_id(self) -> HttpResponse:
        return JsonResponse(
            {
                "success": False,
                "error": {
                    "code": 400,
                    "message": "Invalid 'ride_id'. Must be a positive integer.",
                    "details": None,
                },
            },
            status=400,
        )

