from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional



# class ReviewDTO:
#     def __init__(
#         self,
#         ride_id: int,
#         reviewer_user_id: str,
#         reviewee_user_id: str,
#         rating: int,
#         comment: str | None,
#         created_at,
#     ):
#         self.ride_id = ride_id
#         self.reviewer_user_id = reviewer_user_id
#         self.reviewee_user_id = reviewee_user_id
#         self.rating = rating
#         self.comment = comment
#         self.created_at = created_at

@dataclass
class ReviewDTO:
    ride_id: int
    reviewer_user_id: str
    reviewee_user_id: str
    rating: int
    comment: Optional[str]
    created_at: datetime


@dataclass
class ReviewsSummaryDTO:
    average_rating: float
    reviews: List[ReviewDTO]
