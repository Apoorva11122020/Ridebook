from abc import ABC, abstractmethod
from django.http import HttpResponse
from typing import List
from facebook.interactors.dtos.user_dto import UserDTO

class UserPresenterInterface(ABC):
    @abstractmethod
    def get_all_user(self,user_dto=List[UserDTO]) -> List[UserDTO]:
        pass