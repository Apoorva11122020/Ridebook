# ridebooking/presenters/booking_list_presenter.py
from typing import Any, Dict, List

from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework import status

from ridebooking.interactors.presenter_interfaces.booking_list_presenter_interface import BookingListPresenterInterface
from ridebooking.interactors.dtos.booking_list_dtos import (
    BookingItemDTO,
    UserDTO,
    GroupedBookingsDTO,   # <-- import your DTO
)

class BookingListPresenter(BookingListPresenterInterface):
    @staticmethod
    def _user_dict(user: UserDTO) -> Dict[str, Any]:
        return {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at.isoformat() if user.created_at else None,
        }

    @staticmethod
    def _booking_dict(item: BookingItemDTO) -> Dict[str, Any]:
        return {
            "id": item.id,
            "ride_id": item.ride_id,
            "passenger": BookingListPresenter._user_dict(item.passenger_user),
            "seats_booked": item.seats_booked,
            "status": item.status,
            "booked_at": item.booked_at.isoformat() if item.booked_at else None,
            "cancelled_at": item.cancelled_at.isoformat() if item.cancelled_at else None,
            "cancellation_reason": item.cancellation_reason,
        }

    def present_grouped(self, grouped: GroupedBookingsDTO) ->  HttpResponse:
        def map_items(items: List[BookingItemDTO]) -> List[Dict[str, Any]]:
            return [self._booking_dict(item) for item in items]

        payload = {
            "pending": map_items(grouped.pending),
            "confirmed": map_items(grouped.confirmed),
            "cancelled": map_items(grouped.cancelled),
            "declined": map_items(grouped.declined),
        }
        return Response(payload, status=status.HTTP_200_OK)

    def present_unauthorized(self) ->  HttpResponse:
        return Response(
            {"success": False, "error": {"code": 401, "message": "Unauthorized", "details": None}},
            status=status.HTTP_401_UNAUTHORIZED,
        )
