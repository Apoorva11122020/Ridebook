# ridebooking/interactors/list_user_reviews_interactor.py
from typing import Optional
from ridebooking.interactors.presenter_interfaces.review_presenter_interface import ReviewPresenterInterface
from ridebooking.interactors.storage_interfaces.review_storage_interface import ReviewStorageInterface

# ridebooking/interactors/list_user_reviews_interactor.py


class ListUserReviewsInteractor:
    def __init__(self, storage: ReviewStorageInterface):
        self.storage = storage

    @staticmethod
    def _is_valid_user_id(user_id) -> bool:
        return isinstance(user_id, int) and user_id > 0

    def list_user_reviews(self, user_id: int):
        return self.storage.fetch_reviews_summary(user_id=user_id)

    def list_user_reviews_wrapper(self, user_id: int, presenter: ReviewPresenterInterface):
        if not self._is_valid_user_id(user_id):
            return presenter.present_invalid_user_id()
        summary = self.list_user_reviews(user_id=user_id)
        return presenter.get_reviews_summary_response(summary)

