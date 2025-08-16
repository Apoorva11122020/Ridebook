from abc import abstractmethod,ABC
from django.http import HttpResponse

from facebook.interactors.dtos.post_details_dto import PostDetailsDTO


class GetPostPresenterInterface(ABC):
    @abstractmethod
    def get_post_details_response(self, post_dto) -> HttpResponse:
        pass

    @abstractmethod
    def get_post_comments_replies_response(self, post_dto) -> HttpResponse:
        pass

    @abstractmethod
    def get_invalid_post_id_response(self ):
        pass