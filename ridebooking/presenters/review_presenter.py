from django.http import JsonResponse, HttpResponse
from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO
from ridebooking.interactors.presenter_interfaces.review_presenter_interface import ReviewPresenterInterface
from rest_framework.response import Response
from rest_framework import status

class ReviewPresenter(ReviewPresenterInterface):
    def present_review_created(self, r: ReviewDTO) -> HttpResponse:
        body = {
            "ride_id": r.ride_id,
            "reviewer_user_id": r.reviewer_user_id,
            "reviewee_user_id": r.reviewee_user_id,
            "rating": r.rating,
            "comment": r.comment,
            "created_at": r.created_at.isoformat(),
        }
        return JsonResponse(body, status=201)

    def present_invalid_input(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400,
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

    def present_invalid_user_id(self):
        return Response(
            {
                "success": False,
                "error": {
                    "code": 400,
                    "message": "Path param 'user_id' must be a positive integer.",
                    "details": None,
                },
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
