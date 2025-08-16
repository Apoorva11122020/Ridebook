from typing import List

from facebook.exceptions.custom_exceptions import InvalidUserId
from facebook.models.UserModel import User
from facebook.interactors.dtos.user_dto import UserDTO
from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface

class UserStorageImplementation(UserStorageInterface):
    def get_all_user(self) -> List[UserDTO]:
        users=User.objects.all()

        users_dtos=[
                UserDTO(name=user.name, profile_pic=user.profile_pic)
                for user in users
        ]
        return users_dtos

    def fetch_user_details(self ,user_id: int) -> UserDTO:
        try:
            user = User.objects.get(id=user_id)
            return UserDTO(name=user.name, profile_pic=user.profile_pic)
        except User.DoesNotExist:
            raise InvalidUserId



