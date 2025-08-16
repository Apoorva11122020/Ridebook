from abc import ABC, abstractmethod
from django.http import HttpResponse
from ridebooking.interactors.dtos.review_dtos import ReviewDTO, ReviewsSummaryDTO


class ReviewPresenterInterface(ABC):
    @abstractmethod
    def present_review_created(self, review: ReviewDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_input(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def get_reviews_summary_response(self, summary: ReviewsSummaryDTO):
        raise NotImplementedError

    @abstractmethod
    def present_invalid_user_id(self):
        raise NotImplementedError
