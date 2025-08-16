from typing import Optional
from datetime import datetime
from dataclasses import dataclass

@dataclass
class UserDTO:
    def __init__(self,user_id:int,name:str,email:str,created_at:Optional[datetime]):
        self.user_id=user_id,
        self.name=name,
        self.email=email,
        self.created_at=created_at