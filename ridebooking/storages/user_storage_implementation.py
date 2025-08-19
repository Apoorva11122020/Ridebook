from facebook.exceptions.custom_exceptions import InvalidUserId
from ridebooking.interactors.storage_interfaces.dtos import UserDetailsDTO
from ridebooking.interactors.storage_interfaces.user_storage_interface import \
    UserStorageInterface
from ridebooking.interactors.dtos.user_dto import UserRegistrationDTO, UserLoginDTO, AuthTokensDTO
from ridebooking.models.user import User
from ridebooking.exceptions.custom_exceptions import UserDoesNotExist
from django.contrib.auth.hashers import make_password, check_password
from ridebooking.utils.oauth_utils import create_oauth_tokens, refresh_oauth_token
from ridebooking.interactors.dtos.user_dto import UserDTO
from uuid import UUID

class UserStorageImplementation(UserStorageInterface):

    def get_user_details(self, user_id: str) -> UserDetailsDTO:

        try:
            user_obj = User.objects.get(user_id=user_id)
        except User.DoesNotExist:
            raise UserDoesNotExist
        
        user_details_dto = UserDetailsDTO(
            user_id=user_obj.user_id,
            name=user_obj.name,
            email=user_obj.email,
            password=user_obj.password
        )
        return user_details_dto

    def get_user_by_id(self, user_id:str) -> UserDTO:
       try:
           user_obj = User.objects.get(user_id=user_id)
       except User.DoesNotExist:
           raise InvalidUserId

       return self._convert_user_obj_to_user_dto(user_obj)

    @staticmethod
    def _convert_user_obj_to_user_dto(user_obj: User):
        return UserDTO(
            user_id=str(user_obj.user_id),
            name=user_obj.name,
            email=user_obj.email,
            created_at=user_obj.created_at,
        )

    def register_user(self, user_registration_dto: UserRegistrationDTO) -> AuthTokensDTO:

        if User.objects.filter(email=user_registration_dto.email).exists():
            raise ValueError("User with this email already exists")
        
        user = User.objects.create(
            name=user_registration_dto.name,
            email=user_registration_dto.email,
            password=make_password(user_registration_dto.password)
        )
        

        access_token, refresh_token = create_oauth_tokens(user)
        
        return AuthTokensDTO(
            access_token=access_token.token,
            refresh_token=refresh_token.token
        )

    def login_user(self, user_login_dto: UserLoginDTO) -> AuthTokensDTO:
        try:
            # Find user by email
            user = User.objects.get(email=user_login_dto.email)
        except User.DoesNotExist:
            raise ValueError("Invalid email or password")
        
        # Verify password
        if not check_password(user_login_dto.password, user.password):
            raise ValueError("Invalid email or password")
        
        # Create OAuth tokens using utility function
        access_token, refresh_token = create_oauth_tokens(user)
        
        return AuthTokensDTO(
            access_token=access_token.token,
            refresh_token=refresh_token.token
        )

    def refresh_token(self, refresh_token_string: str) -> AuthTokensDTO:
        # Refresh OAuth token using utility function
        result = refresh_oauth_token(refresh_token_string)
        
        if result is None:
            raise ValueError("Invalid or expired refresh token")
        
        access_token, refresh_token = result
        
        return AuthTokensDTO(
            access_token=access_token.token,
            refresh_token=refresh_token.token
        )