
from ridebooking.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.constants.exception_messages import USER_ID_REQUIRED_MESSAGE

class GetCurrentUserInteractor:
    def __init__(self, storage: UserStorageInterface):
        self.storage = storage

    def get_current_user_wrapper(self, user_id, presenter):
        try:
            dto = self.get_current_user(user_id)
            if dto is None:
                return presenter.present_not_found()
            return presenter.present_user(dto)
        except ValueError:
            return presenter.present_unauthenticated()

    def get_current_user(self, user_id: str):
        self._validate_user_id(user_id)
        dto: UserDTO = self.storage.get_user_by_id(user_id)
        return dto

    @staticmethod
    def _validate_user_id(user_id) -> None:
        if not user_id:
            raise ValueError(USER_ID_REQUIRED_MESSAGE)