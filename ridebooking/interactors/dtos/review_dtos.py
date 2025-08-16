from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

@dataclass

class ReviewDTO:
    def __init__(
        self,
        ride_id: int,
        reviewer_user_id: int,
        reviewee_user_id: int,
        rating: int,
        comment: str | None,
        created_at,
    ):
        self.ride_id = ride_id
        self.reviewer_user_id = reviewer_user_id
        self.reviewee_user_id = reviewee_user_id
        self.rating = rating
        self.comment = comment
        self.created_at = created_at

@dataclass
class ReviewsSummaryDTO:
    average_rating: float
    reviews: List[ReviewDTO]
