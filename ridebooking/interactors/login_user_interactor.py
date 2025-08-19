import re

from ridebooking.constants.constants import (
    EMAIL_REGEX_PATTERN, EMAIL_MAX_LENGTH
)
from ridebooking.constants.exception_messages import (
    LOGIN_EMAIL_REQUIRED_MESSAGE, LOGIN_EMAIL_LENGTH_MESSAGE,
    LOGIN_EMAIL_INVALID_MESSAGE, LOGIN_PASSWORD_REQUIRED_MESSAGE
)
from ridebooking.exceptions.custom_exceptions import InvalidUserDataException
from ridebooking.interactors.dtos.user_dto import UserLoginDTO, AuthTokensDTO
from ridebooking.interactors.presenter_interfaces.user_presenter_interface import \
    UserPresenterInterface
from ridebooking.interactors.storage_interfaces.user_storage_interface import \
    UserStorageInterface


class LoginUserInteractor:
    def __init__(self, user_storage: UserStorageInterface):
        self.user_storage = user_storage

    def login_user_wrapper(self, email: str, password: str, presenter: UserPresenterInterface):
        try:
            auth_tokens = self.login_user(
                email=email,
                password=password
            )
            return presenter.present_user_logged_in(auth_tokens)
        except InvalidUserDataException as e:
            return presenter.present_invalid_input(str(e))
        except ValueError as e:
            return presenter.present_invalid_credentials(str(e))

    def login_user(self, email: str, password: str) -> AuthTokensDTO:
        self._validate_request_body(email=email, password=password)

        user_login_dto = UserLoginDTO(
            email=email,
            password=password
        )

        auth_tokens = self.user_storage.login_user(user_login_dto)
        return auth_tokens

    def _validate_request_body(self, email: str, password: str) -> None:
        self._validate_email(email)
        self._validate_password(password)

    @staticmethod
    def _validate_email(email: str) -> None:
        if not email or not isinstance(email, str):
            raise InvalidUserDataException(LOGIN_EMAIL_REQUIRED_MESSAGE)
        
        if len(email) > EMAIL_MAX_LENGTH:
            raise InvalidUserDataException(LOGIN_EMAIL_LENGTH_MESSAGE)
        
        if not re.match(EMAIL_REGEX_PATTERN, email):
            raise InvalidUserDataException(LOGIN_EMAIL_INVALID_MESSAGE)

    @staticmethod
    def _validate_password(password: str) -> None:
        if not password or not isinstance(password, str):
            raise InvalidUserDataException(LOGIN_PASSWORD_REQUIRED_MESSAGE) 