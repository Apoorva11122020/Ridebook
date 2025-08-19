import re

from ridebooking.exceptions.custom_exceptions import InvalidUserDataException
from ridebooking.interactors.dtos.user_dto import UserRegistrationDTO, \
    AuthTokensDTO
from ridebooking.interactors.presenter_interfaces.user_presenter_interface import \
    UserPresenterInterface
from ridebooking.interactors.storage_interfaces.user_storage_interface import \
    UserStorageInterface
from ridebooking.constants.constants import (
    EMAIL_REGEX_PATTERN, NAME_MIN_LENGTH, NAME_MAX_LENGTH,
    EMAIL_MAX_LENGTH, PASSWORD_MIN_LENGTH, PASSWORD_MAX_LENGTH
)
from ridebooking.constants.exception_messages import (
    NAME_REQUIRED_MESSAGE, NAME_LENGTH_MESSAGE, EMAIL_REQUIRED_MESSAGE,
    EMAIL_LENGTH_MESSAGE, EMAIL_INVALID_MESSAGE, PASSWORD_REQUIRED_MESSAGE,
    PASSWORD_LENGTH_MESSAGE
)


class RegisterUserInteractor:
    def __init__(self, user_storage: UserStorageInterface):
        self.user_storage = user_storage

    def register_user_wrapper(
            self, name: str, email: str, password: str,
            presenter: UserPresenterInterface):
        try:
            auth_tokens = self.register_user(
                name=name, email=email, password=password)
            return presenter.present_user_registered(auth_tokens)
        except InvalidUserDataException as e:
            return presenter.present_invalid_input(str(e))
        except ValueError as e:
            return presenter.present_user_already_exists(str(e))

    def register_user(
            self, name: str, email: str, password: str) -> AuthTokensDTO:

        self._validate_request_body(name=name, email=email, password=password)

        user_registration_dto = UserRegistrationDTO(
            name=name,
            email=email,
            password=password
        )

        auth_tokens = self.user_storage.register_user(user_registration_dto)
        return auth_tokens

    def _validate_request_body(self, name: str, email: str, password: str) -> None:
        self._validate_name(name)
        self._validate_email(email)
        self._validate_password(password)

    @staticmethod
    def _validate_name(name: str) -> None:
        if not name or not isinstance(name, str):
            raise InvalidUserDataException(NAME_REQUIRED_MESSAGE)
        
        if len(name) < NAME_MIN_LENGTH or len(name) > NAME_MAX_LENGTH:
            raise InvalidUserDataException(NAME_LENGTH_MESSAGE)

    @staticmethod
    def _validate_email(email: str) -> None:
        if not email or not isinstance(email, str):
            raise InvalidUserDataException(EMAIL_REQUIRED_MESSAGE)
        
        if len(email) > EMAIL_MAX_LENGTH:
            raise InvalidUserDataException(EMAIL_LENGTH_MESSAGE)
        
        if not re.match(EMAIL_REGEX_PATTERN, email):
            raise InvalidUserDataException(EMAIL_INVALID_MESSAGE)

    @staticmethod
    def _validate_password(password: str) -> None:
        if not password or not isinstance(password, str):
            raise InvalidUserDataException(PASSWORD_REQUIRED_MESSAGE)
        
        if len(password) < PASSWORD_MIN_LENGTH or len(password) > PASSWORD_MAX_LENGTH:
            raise InvalidUserDataException(PASSWORD_LENGTH_MESSAGE)
