from typing import List

from django.core.exceptions import ObjectDoesNotExist
from facebook.exceptions.custom_exceptions import InvalidCommentDataException
from facebook.models.CommentModel import Comment
from facebook.interactors.dtos.post_details_dto import CommentDTO, CommentNewDTO
from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
from facebook.storages.reaction_storage_implementation import ReactionStorageImplementation

class CommentStorageImplementation(CommentStorageInterface):
    def fetch_post_comments(self, post_id:int) -> List[CommentNewDTO]:
        try:
            c=(
                Comment.objects
                .filter(post_id=post_id, parent_comment__isnull=True)
                .select_related('commented_by')
            )


        except ObjectDoesNotExist:
            raise InvalidCommentDataException("Comment not found")

        comment_dtos= [CommentNewDTO(
            comment_id=comment.id,
            content=comment.content,
            commented_at=comment.commented_at,
            commented_by=comment.commented_by_id,
            post=comment.post_id,
            parent_comment=comment.parent_comment_id,
        )
            for comment in c
            ]
        return comment_dtos


    def fetch_comment_replies(self,comment_id:int) ->List[CommentNewDTO]:
        try:

            replies = Comment.objects.filter(parent_comment_id=comment_id).select_related('commented_by')
        except ObjectDoesNotExist:
            raise ValueError("No replies found for the given comment.")

        reply_dtos = [
            CommentNewDTO(
                comment_id=reply.id,
                content=reply.content,
                commented_at=reply.commented_at,
                commented_by=reply.commented_by_id,
                post=reply.post_id,
                parent_comment=reply.parent_comment_id,
            )
            for reply in replies
        ]

        return reply_dtos




