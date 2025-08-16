from abc import ABC, abstractmethod
from typing import List
from django.http import HttpResponse

from ridebooking.interactors.dtos.review_dtos import ReviewsSummaryDTO
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchItemDTO

class RideSearchPresenterInterface(ABC):
    @abstractmethod
    def present_results(self, items: List[RideSearchItemDTO]) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_input(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_unauthorized(self, message: str) -> HttpResponse:
        pass

    def get_reviews_summary_response(self, summary: ReviewsSummaryDTO):
        pass

    def invalid_user_id(self, message: str):
        pass
