from typing import Optional
from django.http import HttpResponse

from ridebooking.interactors.dtos.user_dto import TokenRefreshDTO, AuthTokensDTO
from ridebooking.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
from ridebooking.interactors.presenter_interfaces.user_presenter_interface import UserPresenterInterface
from ridebooking.exceptions.custom_exceptions import InvalidUserDataException
from ridebooking.constants.exception_messages import (
    REFRESH_TOKEN_REQUIRED_MESSAGE
)


class RefreshTokenInteractor:
    def __init__(self, user_storage: UserStorageInterface):
        self.user_storage = user_storage

    def refresh_token_wrapper(self, refresh_token: str, presenter: UserPresenterInterface):
        try:
            auth_tokens = self.refresh_token(refresh_token=refresh_token)
            return presenter.present_token_refreshed(auth_tokens)
        except InvalidUserDataException as e:
            return presenter.present_invalid_input(str(e))
        except ValueError as e:
            return presenter.present_invalid_refresh_token(str(e))

    def refresh_token(self, refresh_token: str) -> AuthTokensDTO:
        self._validate_request_body(refresh_token=refresh_token)

        token_refresh_dto = TokenRefreshDTO(
            refresh_token=refresh_token
        )

        auth_tokens = self.user_storage.refresh_token(token_refresh_dto.refresh_token)
        return auth_tokens

    def _validate_request_body(self, refresh_token: str) -> None:
        self._validate_refresh_token(refresh_token)

    @staticmethod
    def _validate_refresh_token(refresh_token: str) -> None:
        if not refresh_token or not isinstance(refresh_token, str):
            raise InvalidUserDataException(REFRESH_TOKEN_REQUIRED_MESSAGE) 