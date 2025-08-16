from typing import List
from abc import ABC, abstractmethod
from facebook.interactors.dtos.user_dto import UserDTO

class UserStorageInterface(ABC):
    @abstractmethod
    def get_all_user(self) -> List[UserDTO]:
        pass

    @abstractmethod
    def fetch_user_details(self, user_id: int) -> UserDTO:
        pass