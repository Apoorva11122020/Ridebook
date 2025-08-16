from typing import List

from django.http import JsonResponse

from facebook.interactors.dtos.post_details_dto import CommentDTO
from facebook.interactors.presenter_interfaces.comment_presenter_interface import CommentPresenterInterface
from facebook.interactors.presenter_interfaces.reaction_presenter_interface import ReactionPresenterInterface
from facebook.presenters.reaction_presenter import ReactionPresenter

class CommentPresenter(CommentPresenterInterface):
    def __init__(self,reaction_presenter:ReactionPresenterInterface=None):
        self.react=reaction_presenter or ReactionPresenter()


    def present_comments(self, comment_dto:List[CommentDTO]) -> JsonResponse:
        def build_item(c: CommentDTO) -> dict:
            return {
                "comment_id": c.comment_id,
                "commenter": {"user_id": c.commenter_user_id, "name": c.commenter_name,
                              "profile_pic": c.commenter_profile_pic},
                "commented_at": c.commented_at.isoformat(),
                "content": c.comment_content,
                "reactions": self.react.present_reactions(c.reactions).json(),
                "replies_count": c.replies_count,
                "replies": list(map(build_item, c.replies)) if c.replies else []
            }

        return JsonResponse(list(map(build_item, comment_dto)), safe=False)

