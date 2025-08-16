from abc import abstractmethod,ABC
from django.http import HttpResponse
from typing import List
from facebook.interactors.dtos.post_details_dto import CommentDTO, CommentReplyDTO


class CommentPresenterInterface(ABC):
    @abstractmethod
    def present_comments(self, comment_dto:List[CommentDTO]) -> HttpResponse:
        pass

    def present_comments_and_replies_response(self,comment_reply_dto=List[CommentReplyDTO])->HttpResponse:
        pass