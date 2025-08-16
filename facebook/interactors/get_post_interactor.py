from facebook.exceptions.custom_exceptions import InvalidPostId
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO, CommentDTO, ReactionDTO
from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.interactors.storage_interfaces.reaction_storage_interface import ReactionStorageInterface
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
from facebook.models.CommentModel import Comment

class GetPostInteractor:
    def __init__(self,
                 post_storage: PostStorageInterface,
                 reaction_storage: ReactionStorageInterface,
                 comment_storage: CommentStorageInterface,
                 user_storage: UserStorageInterface,
                 ):
        self.post_storage = post_storage
        self.reaction_storage = reaction_storage
        self.comment_storage = comment_storage
        self.user_storage = user_storage



    def get_post_wrapper(self,post_id:int,presenter:GetPostPresenterInterface):
        try:
            get_post_details=self.get_post_details(post_id)
            return presenter.get_post_details_response(get_post_details)
        except InvalidPostId:
            return presenter.get_invalid_post_id_response()

    def get_post_details(self, post_id: int):
        post = self.post_storage.fetch_post(post_id)
        user_details= self.user_storage.fetch_user_details(post.posted_by)
        post_reactions = self.reaction_storage.fetch_post_reactions(post_id)
        comment_reactions=self.reaction_storage.fetch_comment_reactions(post_id)
        comments = self.comment_storage.fetch_post_comments(post_id)
        comment_replies=self.comment_storage.fetch_comment_replies(post_id)

        post_reaction_types = [reaction for reaction in post_reactions.types]
        comment_reaction_types = [reaction for reaction in comment_reactions.types]


        post_reaction_count = {reaction_type: post_reaction_types.count(reaction_type) for reaction_type in
                               set(post_reaction_types)}
        comment_reaction_count = {reaction_type: comment_reaction_types.count(reaction_type) for reaction_type in
                                  set(comment_reaction_types)}


        post_reactions_dto = ReactionDTO(
            count=sum(post_reaction_count.values()),
            types=[reaction_type for reaction_type in post_reaction_count]
        )

        comment_reactions_dto = ReactionDTO(
            count=sum(comment_reaction_count.values()),
            types=[reaction_type for reaction_type in comment_reaction_count]
        )

        replies_dto = [CommentDTO(
            comment_id=reply.comment_id,
            commenter_user_id=reply.commented_by,
            commenter_name=user_details.name,
            commenter_profile_pic=user_details.profile_pic,
            commented_at=reply.commented_at,
            comment_content=reply.content,
            reactions=self.reaction_storage.fetch_comment_reactions(reply.comment_id),
            replies_count=0,
            replies=[],
        ) for reply in comment_replies]

        comments_dto = [
            CommentDTO(
                comment_id=comm.comment_id,
                commenter_user_id=post.posted_by,
                commenter_name=user_details.name,
                commenter_profile_pic=user_details.profile_pic,
                commented_at=comm.commented_at,
                comment_content=comm.content,
                reactions=comment_reactions_dto,
                replies_count= Comment.objects.filter(parent_comment=comm.comment_id).count(),
                replies=replies_dto,
            ) for comm in comments
        ]

        post_dto = PostDetailsDTO(
            post_id=post.id,
            posted_by_user_id=post.posted_by,
            posted_by_name=user_details.name,
            posted_by_profile_pic=user_details.profile_pic,
            posted_at=post.posted_at,
            post_content=post.content,
            reactions=post_reactions_dto,
            comments=comments_dto,
            comment_count=len(comments_dto)
        )
        return post_dto

