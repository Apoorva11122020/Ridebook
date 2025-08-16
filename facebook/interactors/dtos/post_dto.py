from datetime import datetime
class PostDTO:
    def __init__(self, content:str, posted_at:datetime, posted_by:int,id:int):
        self.id = id
        self.content = content
        self.posted_at = posted_at
        self.posted_by = posted_by

