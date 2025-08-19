# ridebooking/interactors/list_user_reviews_interactor.py
from typing import Optional
from ridebooking.interactors.presenter_interfaces.review_presenter_interface import ReviewPresenterInterface
from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface
from uuid import UUID
from ridebooking.constants.exception_messages import USER_ID_REQUIRED_MESSAGE

class ListUserReviewsInteractor:
    def __init__(self, storage: ReviewStorageInterface):
        self.storage = storage

    def list_user_reviews_wrapper(self, user_id: str, presenter: ReviewPresenterInterface):
        try:
            self._validate_user_id(user_id)
            
            summary = self.list_user_reviews(user_id=user_id)
            return presenter.get_reviews_summary_response(summary)
        except ValueError:
            return presenter.present_invalid_user_id()

    def list_user_reviews(self, user_id: str):
        return self.storage.fetch_reviews_summary(user_id=user_id)

    @staticmethod
    def _validate_user_id(user_id: str) -> None:
        if not user_id:
            raise ValueError(USER_ID_REQUIRED_MESSAGE)
        
        try:
            UUID(str(user_id))
        except Exception:
            raise ValueError("Invalid user ID format")

