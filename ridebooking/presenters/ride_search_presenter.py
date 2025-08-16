from typing import List, Dict, Any
from django.http import JsonResponse, HttpResponse

from ridebooking.interactors.dtos.review_dtos import ReviewsSummaryDTO
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchItemDTO
from ridebooking.interactors.presenter_interfaces.ride_search_presenter_interface import RideSearchPresenterInterface

class RideSearchPresenter(RideSearchPresenterInterface):
    def present_results(self, items: List[RideSearchItemDTO]) -> HttpResponse:
        payload: List[Dict[str, Any]] = []
        for it in items:
            payload.append({
                "ride_id": it.ride_id,
                "from_location": it.from_location,
                "to_location": it.to_location,
                "departure_datetime": it.departure_datetime.isoformat(),
                "price_per_seat": float(it.price_per_seat),
                "available_seats": it.available_seats,
                "rider": {
                    "name": it.rider.name,
                    "rating": it.rider.rating if it.rider.rating is not None else 0.0
                },
                "vehicle": {
                    "category": it.vehicle.category,
                    "car_type": it.vehicle.car_type,
                    "vehicle_number": it.vehicle.vehicle_number
                }
            })
        return JsonResponse(payload, safe=False, status=200)

    def present_invalid_input(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400
        )

    def present_unauthorized(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 401, "message": message, "details": None}},
            status=401
        )

    def get_reviews_summary_response(self, summary: ReviewsSummaryDTO):
        data = {
            "average_rating": round(summary.average_rating, 2),
            "reviews": [
                {
                    "ride_id": r.ride_id,
                    "reviewer_user_id": r.reviewer_user_id,
                    "reviewee_user_id": r.reviewee_user_id,
                    "rating": r.rating,
                    "comment": r.comment,
                    "created_at": r.created_at.isoformat(),
                } for r in summary.reviews
            ],
        }
        return JsonResponse(data, status=200)

    def invalid_user_id(self, message: str):
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400
        )
