# ridebooking/storages/review_storage_implementation.py
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist

from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface
from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO
from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.review import Review

from typing import List, Dict
from django.db.models import Avg

class ReviewStorageImplementation(ReviewStorageInterface):
    def create_review(
        self,
        ride_id: int,
        reviewer_user_id: str,
        reviewee_user_id: str,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:

        try:
            Ride.objects.only("ride_id").get(ride_id=ride_id)
            User.objects.only("user_id").get(user_id=reviewer_user_id)
            User.objects.only("user_id").get(user_id=reviewee_user_id)
        except ObjectDoesNotExist:
            raise ValueError("Invalid ride_id or user_id")

        created_at = timezone.now()
        obj = Review.objects.create(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=rating,
            comment=comment,
            created_at=created_at,
        )

        return ReviewDTO(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=obj.rating,
            comment=obj.comment,
            created_at=obj.created_at,
        )

    def fetch_reviews_summary(self, user_id: str) -> ReviewsSummaryDTO:
        base_qs = Review.objects.filter(reviewee_user_id=user_id)

        avg_val = float(base_qs.aggregate(avg=Avg("rating"))["avg"] or 0.0)

        rows = (
            base_qs
            .order_by("-created_at")
            .values_list(
                "ride_id",
                "reviewer_user_id",
                "reviewee_user_id",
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

    def get_rider_user_id_for_ride(self, ride_id: int):
        rider_uid = (
            Ride.objects
            .filter(ride_id=ride_id)
            .values_list("rider_user_id", flat=True)
            .first()
        )
        if rider_uid is None:
            raise ObjectDoesNotExist("Ride not found")
        return rider_uid

    def get_reviews_for_users(self, user_ids: List[str]) -> List[ReviewDTO]:
        if not user_ids:
            return []
        rows = (
            Review.objects
            .filter(reviewee_user_id__in=user_ids)
            .values("ride_id", "reviewer_user_id", "reviewee_user_id", "rating", "comment", "created_at")
        )
        return [
            ReviewDTO(
                ride_id=row["ride_id"],
                reviewer_user_id=str(row["reviewer_user_id"]),
                reviewee_user_id=str(row["reviewee_user_id"]),
                rating=int(row["rating"]),
                comment=row["comment"],
                created_at=row["created_at"],
            )
            for row in rows
        ]

    def get_average_ratings_for_users(self, user_ids: List[str]) -> Dict[str, float]:
        if not user_ids:
            return {}
        
        rows = (
            Review.objects
            .filter(reviewee_user_id__in=user_ids)
            .values("reviewee_user_id")
            .annotate(avg_rating=Avg("rating"))
        )
        
        return {str(row["reviewee_user_id"]): float(row["avg_rating"]) for row in rows}


