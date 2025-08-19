from django.http import HttpResponse
from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface
from ridebooking.interactors.presenter_interfaces.review_presenter_interface import ReviewPresenterInterface
from ridebooking.interactors.dtos.review_dtos import ReviewDTO
from ridebooking.constants.constants import RIDE_ID_MIN_VALUE, RATING_MIN_VALUE, RATING_MAX_VALUE
from ridebooking.constants.exception_messages import (
    REVIEW_RIDE_ID_INVALID_MESSAGE, REVIEW_RATING_INVALID_MESSAGE
)

class InvalidReviewDataException(Exception):
    pass

class CreateReviewInteractor:
    def __init__(self, storage: ReviewStorageInterface):
        self.storage = storage

    def create_review_wrapper(
        self,
        reviewer_user_id: str,
        ride_id: int,
        reviewee_user_id: str,
        rating: int,
        comment: str | None,
        presenter: ReviewPresenterInterface,
    ) -> HttpResponse:
        try:
            self._validate_request_body(ride_id=ride_id, rating=rating)
            
            review = self.create_review(
                reviewer_user_id=reviewer_user_id,
                ride_id=ride_id,
                reviewee_user_id=reviewee_user_id,
                rating=rating,
                comment=comment,
            )
            return presenter.present_review_created(review)
        except (InvalidReviewDataException, ValueError) as e:
            return presenter.present_invalid_input(str(e))

    def create_review(
        self,
        reviewer_user_id: str,
        ride_id: int,
        reviewee_user_id: str,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:
        return self.storage.create_review(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=rating,
            comment=(comment or None),
        )

    def _validate_request_body(self, ride_id: int, rating: int) -> None:
        self._validate_ride_id(ride_id)
        self._validate_rating(rating)

    @staticmethod
    def _validate_ride_id(ride_id: int) -> None:
        if not isinstance(ride_id, int) or ride_id < RIDE_ID_MIN_VALUE:
            raise InvalidReviewDataException(REVIEW_RIDE_ID_INVALID_MESSAGE)

    @staticmethod
    def _validate_rating(rating: int) -> None:
        if not isinstance(rating, int) or rating < RATING_MIN_VALUE or rating > RATING_MAX_VALUE:
            raise InvalidReviewDataException(REVIEW_RATING_INVALID_MESSAGE)
