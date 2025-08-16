from django.http import HttpResponse
from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface
from ridebooking.interactors.presenter_interfaces.review_presenter_interface import ReviewPresenterInterface
from ridebooking.interactors.dtos.review_dtos import ReviewDTO

class InvalidReviewDataException(Exception):
    pass

class CreateReviewInteractor:
    def __init__(self, storage: ReviewStorageInterface):
        self.storage = storage

    def create_review_wrapper(
        self,
        reviewer_user_id: int,       # from query (?user_id=)
        ride_id: int,
        reviewee_user_id: int,
        rating: int,
        comment: str | None,
        presenter: ReviewPresenterInterface,
    ) -> HttpResponse:
        try:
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
        reviewer_user_id: int,
        ride_id: int,
        reviewee_user_id: int,
        rating: int,
        comment: str | None,
    ) -> ReviewDTO:
        # minimal validations per spec
        if not isinstance(reviewer_user_id, int) or reviewer_user_id <= 0:
            raise InvalidReviewDataException("Query param 'user_id' must be a positive integer.")
        if not isinstance(ride_id, int) or ride_id <= 0:
            raise InvalidReviewDataException("'ride_id' must be a positive integer.")
        if not isinstance(reviewee_user_id, int) or reviewee_user_id <= 0:
            raise InvalidReviewDataException("'reviewee_user_id' must be a positive integer.")
        if not isinstance(rating, int) or rating < 1 or rating > 5:
            raise InvalidReviewDataException("'rating' must be an integer between 1 and 5.")

        # allow empty/None comment
        return self.storage.create_review(
            ride_id=ride_id,
            reviewer_user_id=reviewer_user_id,
            reviewee_user_id=reviewee_user_id,
            rating=rating,
            comment=(comment or None),
        )
