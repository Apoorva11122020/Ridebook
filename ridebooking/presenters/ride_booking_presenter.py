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
    def _user_dict(user: UserDTO) -> Dict[str, Any]:
        return {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at,
        }

    @staticmethod
    def _serialize_booking(item: BookingItemDTO) -> Dict[str, Any]:
        passenger = item.passenger_user


        return {
            "id": item.id,
            "ride_id": item.ride_id,
            "passenger": {
                "user_id": passenger.user_id,
                "name": passenger.name,
                "email": passenger.email,
                "created_at": passenger.created_at,
            },
            "seats_booked": item.seats_booked,
            "status": getattr(item.status, "value", item.status),  # Enum → value
            "booked_at": item.booked_at,
            "cancelled_at": item.cancelled_at,
            "cancellation_reason": item.cancellation_reason,
        }

    def present_list(self, items: List[BookingItemDTO]) -> HttpResponse:
        payload = [self._serialize_booking(it) for it in items]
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

