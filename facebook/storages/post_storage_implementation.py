from django.core.exceptions import ObjectDoesNotExist
from facebook.exceptions.custom_exceptions import InvalidPostId
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO
from facebook.interactors.dtos.post_dto import PostDTO

from facebook.models.PostModel import Post
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface

class PostStorageImplementation(PostStorageInterface):
    def fetch_post(self, post_id:int) -> PostDTO:
        try:
            p= (
                Post.objects
                .select_related('posted_by')
                .only('id', 'content', 'posted_at', 'posted_by__id', 'posted_by__name', 'posted_by__profile_pic')
                .get(id=post_id)
            )
        except Post.DoesNotExist:
            # raise InvalidPostDataException(f"Post {post_id} not found")
            raise InvalidPostId

        return PostDTO(
            id=p.id,
            content=p.content,
            posted_at=p.posted_at,
            posted_by=p.posted_by_id,
        )

