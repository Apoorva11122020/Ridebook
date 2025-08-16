
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.interactors.presenter_interfaces.create_post_presenter_interface import CreatePostPresenterInterface
from facebook.exceptions.custom_exceptions import InvalidPostDataException

class CreatePostInteractor:
    def __init__(self, storage: PostStorageInterface, presenter: CreatePostPresenterInterface):
        self.storage = storage
        self.presenter = presenter

    def create_post(self, user_id: int, content: str):
        if not user_id or not content:
            raise InvalidPostDataException("user_id and content are required")
        post_dto = self.storage.create_post(user_id=user_id, content=content)
        return self.presenter.get_create_post_response(post_dto)

