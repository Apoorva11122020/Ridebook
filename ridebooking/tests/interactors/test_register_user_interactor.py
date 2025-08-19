import pytest
from unittest.mock import Mock, patch
from ridebooking.interactors.register_user_interactor import RegisterUserInteractor
from ridebooking.interactors.dtos.user_dto import UserRegistrationDTO, AuthTokensDTO
from ridebooking.exceptions.custom_exceptions import InvalidUserDataException


class TestRegisterUserInteractor:
    
    def setup_method(self):
        self.mock_storage = Mock()
        self.interactor = RegisterUserInteractor(user_storage=self.mock_storage)
        self.mock_presenter = Mock()

    def test_register_user_success(self):
        # Arrange
        name = "John Doe"
        email = "john@example.com"
        password = "password123"
        
        expected_auth_tokens = AuthTokensDTO(
            access_token="mock_access_token",
            refresh_token="mock_refresh_token"
        )
        
        self.mock_storage.register_user.return_value = expected_auth_tokens
        
        # Act
        result = self.interactor.register_user(name, email, password)
        
        # Assert
        assert result == expected_auth_tokens
        self.mock_storage.register_user.assert_called_once()
        
        # Verify the DTO passed to storage
        call_args = self.mock_storage.register_user.call_args[0][0]
        assert isinstance(call_args, UserRegistrationDTO)
        assert call_args.name == name
        assert call_args.email == email
        assert call_args.password == password

    def test_register_user_invalid_name_empty(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'name' is required"):
            self.interactor.register_user("", "john@example.com", "password123")

    def test_register_user_invalid_name_too_short(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'name' must be between 2 and 100 characters"):
            self.interactor.register_user("J", "john@example.com", "password123")

    def test_register_user_invalid_name_too_long(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'name' must be between 2 and 100 characters"):
            self.interactor.register_user("J" * 101, "john@example.com", "password123")

    def test_register_user_invalid_email_empty(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'email' is required"):
            self.interactor.register_user("John Doe", "", "password123")

    def test_register_user_invalid_email_format(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'email' must be a valid email address"):
            self.interactor.register_user("John Doe", "invalid-email", "password123")

    def test_register_user_invalid_email_too_long(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'email' must not exceed 255 characters"):
            self.interactor.register_user("John Doe", "a" * 250 + "@example.com", "password123")

    def test_register_user_invalid_password_empty(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'password' is required"):
            self.interactor.register_user("John Doe", "john@example.com", "")

    def test_register_user_invalid_password_too_short(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'password' must be between 8 and 128 characters"):
            self.interactor.register_user("John Doe", "john@example.com", "123")

    def test_register_user_invalid_password_too_long(self):
        # Act & Assert
        with pytest.raises(InvalidUserDataException, match="Field 'password' must be between 8 and 128 characters"):
            self.interactor.register_user("John Doe", "john@example.com", "a" * 129)

    def test_register_user_wrapper_success(self):
        # Arrange
        name = "John Doe"
        email = "john@example.com"
        password = "password123"
        
        expected_auth_tokens = AuthTokensDTO(
            access_token="mock_access_token",
            refresh_token="mock_refresh_token"
        )
        
        self.mock_storage.register_user.return_value = expected_auth_tokens
        
        # Act
        self.interactor.register_user_wrapper(name, email, password, self.mock_presenter)
        
        # Assert
        self.mock_presenter.present_user_registered.assert_called_once_with(expected_auth_tokens)

    def test_register_user_wrapper_invalid_data(self):
        # Arrange
        name = ""
        email = "john@example.com"
        password = "password123"
        
        # Act
        self.interactor.register_user_wrapper(name, email, password, self.mock_presenter)
        
        # Assert
        self.mock_presenter.present_invalid_input.assert_called_once()
        assert "Field 'name' is required" in self.mock_presenter.present_invalid_input.call_args[0][0]

    def test_register_user_wrapper_user_already_exists(self):
        # Arrange
        name = "John Doe"
        email = "john@example.com"
        password = "password123"
        
        self.mock_storage.register_user.side_effect = ValueError("User with this email already exists")
        
        # Act
        self.interactor.register_user_wrapper(name, email, password, self.mock_presenter)
        
        # Assert
        self.mock_presenter.present_user_already_exists.assert_called_once_with("User with this email already exists") 