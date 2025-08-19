from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO
from typing import List, Dict

class ReviewStorageInterface:
    def create_review(
        self,
        ride_id: int,
        reviewer_user_id: str,
        reviewee_user_id: str,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:
        pass

    def fetch_reviews_summary(self, user_id: str) -> ReviewsSummaryDTO:
        pass

    def get_rider_user_id_for_ride(self, ride_id: int):
        pass

    def get_reviews_for_users(self, user_ids: List[str]) -> List[ReviewDTO]:
        pass

    def get_average_ratings_for_users(self, user_ids: List[str]) -> Dict[str, float]:
        pass

