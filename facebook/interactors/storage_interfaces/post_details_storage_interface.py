from abc import ABC,abstractmethod
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO

class PostDetailsStorageInterface(ABC):
    """Interface for post details storage."""
    @abstractmethod
    def get_post_details(self, post_id: int) -> PostDetailsDTO:
        pass