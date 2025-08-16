import abc

from django.http import HttpResponse


class CreatePostPresenterInterface:
    @abc.abstractmethod
    def get_create_post_response(self,post_dto) -> HttpResponse:
        pass
