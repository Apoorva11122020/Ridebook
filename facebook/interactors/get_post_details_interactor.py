from facebook.exceptions.custom_exceptions import InvalidPostDataException

from facebook.interactors.dtos.post_dto import PostDTO

from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.interactors.dtos.post_dto import PostDTO
from facebook.exceptions.custom_exceptions import InvalidPostId
from  facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
class GetPostDetailsInteractor:
    def __init__(self,post_storage:PostStorageInterface):
        self.post_storage=post_storage


    def get_post_details_wrapper(self,post_id:int,presenter:GetPostPresenterInterface):
        try:
            post_details=self.get_post_details(post_id)
            return presenter.get_post_details_response(post_details)
        except InvalidPostId:
            return presenter.get_invalid_post_id_response()

    def get_post_details(self,post_id:int)->PostDTO:
        return self.post_storage.fetch_post(post_id)
