from django.http import HttpResponse, JsonResponse

from facebook.interactors.dtos.post_details_dto import ReactionDTO
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.interactors.presenter_interfaces.reaction_presenter_interface import ReactionPresenterInterface

class ReactionPresenter(ReactionPresenterInterface):
    def present_reactions(self, reaction_dto:ReactionDTO) -> JsonResponse:
        body={
            "count": reaction_dto.count,
            "types": reaction_dto.types,
        }
        return JsonResponse(body,status=200)