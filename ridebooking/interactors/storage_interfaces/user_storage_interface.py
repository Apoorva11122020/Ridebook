from abc import ABC,abstractmethod

from schema import Optional

from ridebooking.interactors.storage_interfaces.dtos import UserDetailsDTO
from ridebooking.interactors.dtos.user_dto import UserDTO
from ridebooking.interactors.dtos.user_dto import UserRegistrationDTO, UserLoginDTO, AuthTokensDTO, TokenRefreshDTO


class UserStorageInterface(ABC):

    @abstractmethod
    def get_user_details(self, user_id: str) -> UserDetailsDTO:
        pass

    @abstractmethod
    def get_user_by_id(self, user_id:str) -> UserDTO:
        pass

    @abstractmethod
    def register_user(self, user_registration_dto: UserRegistrationDTO) -> AuthTokensDTO:
        pass

    @abstractmethod
    def login_user(self, user_login_dto: UserLoginDTO) -> AuthTokensDTO:
        pass

    @abstractmethod
    def refresh_token(self, refresh_token_string: str) -> AuthTokensDTO:
        pass
