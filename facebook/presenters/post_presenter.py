from django.http import JsonResponse
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.presenters.comment_presenter import CommentPresenter
from facebook.presenters.reaction_presenter import ReactionPresenter

class PostPresenter(GetPostPresenterInterface):
    def __init__(self,reaction_presenter:ReactionPresenter=None,comment_presenter:CommentPresenter=None):
        self.react=reaction_presenter or ReactionPresenter()
        self.comm=comment_presenter or CommentPresenter(self.react)

    def prepare_post_details_response(self, p: PostDetailsDTO) -> JsonResponse:
        data = {
            "post_id": p.post_id,
            "posted_by": {"user_id": p.posted_by_user_id, "name": p.posted_by_name,
                          "profile_pic": p.posted_by_profile_pic},
            "posted_at": p.posted_at.isoformat(),
            "content": p.post_content,
            "reactions": self.react.present_reactions(p.reactions).json(),
            "comments": self.comm.present_comments(p.comments).json(),
            "comments_count": p.comments_count,
        }
        return JsonResponse(data)

