# ridebooking/storages/review_storage_implementation.py
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist

from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface
from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO
from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.review import Review

from typing import List
from django.db.models import Avg

class ReviewStorageImplementation(ReviewStorageInterface):
    def create_review(
        self,
        ride_id: int,
        reviewer_user_id: int,
        reviewee_user_id: int,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:

        # validate existence
        try:
            Ride.objects.only("ride_id").get(ride_id=ride_id)
            User.objects.only("user_id").get(user_id=reviewer_user_id)
            User.objects.only("user_id").get(user_id=reviewee_user_id)
        except ObjectDoesNotExist:
            raise ValueError("Invalid ride_id or user_id")

        created_at = timezone.now()  # naive if USE_TZ=False
        obj = Review.objects.create(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=rating,
            comment=comment,
            created_at=created_at,
        )

        # Use the known inputs to fill IDs (no *_id attribute access)
        return ReviewDTO(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=obj.rating,
            comment=obj.comment,
            created_at=obj.created_at,
        )

    def fetch_reviews_summary(self, user_id: int) -> ReviewsSummaryDTO:
        base_qs = Review.objects.filter(reviewee_user_id=user_id)

        avg_val = float(base_qs.aggregate(avg=Avg("rating"))["avg"] or 0.0)

        rows = (
            base_qs
            .order_by("-created_at")
            .values_list(
                "ride_id",            # FK column
                "reviewer_user_id",   # FK column
                "reviewee_user_id",   # FK column
                "rating",
                "comment",
                "created_at",
            )
        )

        items: List[ReviewDTO] = [
            ReviewDTO(
                ride_id=ride_id,
                reviewer_user_id=reviewer_id,
                reviewee_user_id=reviewee_id,
                rating=rating,
                comment=comment,
                created_at=created_at,
            )
            for (ride_id, reviewer_id, reviewee_id, rating, comment, created_at) in rows
        ]

        return ReviewsSummaryDTO(average_rating=avg_val, reviews=items)


