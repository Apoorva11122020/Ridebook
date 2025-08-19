from abc import ABC, abstractmethod
from django.http import HttpResponse
from ridebooking.interactors.dtos.user_dto import AuthTokensDTO, UserDTO


class UserPresenterInterface(ABC):
    @abstractmethod
    def present_user_registered(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_user_logged_in(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_token_refreshed(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_input(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_credentials(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_invalid_refresh_token(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_user_already_exists(self, message: str) -> HttpResponse:
        pass

    @abstractmethod
    def present_user(self, user: UserDTO) -> HttpResponse:
        pass


    def present_unauthenticated(self) -> HttpResponse:
        pass


    def present_not_found(self) -> HttpResponse:
        pass
