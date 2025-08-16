from typing import List

from facebook.interactors.dtos.post_details_dto import CommentNewDTO


class CommentStorageInterface:
    def fetch_post_comments(self,post_id:int)->List[CommentNewDTO]:
        pass

    def fetch_comment_replies(self,comment_id:int)->List[CommentNewDTO]:
        pass

