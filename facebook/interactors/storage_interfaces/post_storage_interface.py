from abc import ABC, abstractmethod
from facebook.models.PostModel import Post
from facebook.interactors.dtos.post_dto import PostDTO
class PostStorageInterface(ABC):
    @abstractmethod
    def fetch_post(self, post_id:int) -> PostDTO:
        pass
