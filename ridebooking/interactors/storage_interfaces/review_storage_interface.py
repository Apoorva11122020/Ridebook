from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO


class ReviewStorageInterface:
    def create_review(
        self,
        ride_id: int,
        reviewer_user_id: int,
        reviewee_user_id: int,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:
        pass

    def fetch_reviews_summary(self, user_id: int) -> ReviewsSummaryDTO:
        pass

