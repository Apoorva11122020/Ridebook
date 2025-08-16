from facebook.interactors.dtos.post_details_dto import ReactionDTO
from abc import abstractmethod,ABC
from django.http import HttpResponse
from facebook.interactors.dtos.post_details_dto import ReactionDTO
class ReactionPresenterInterface(ABC):
    @abstractmethod
    def present_reactions(self, reaction_dto:ReactionDTO) -> HttpResponse:
        pass