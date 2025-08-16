from datetime import datetime
from typing import List

class ReactionDTO:
    def __init__(self,count: int,types: List[str]):
        self.count = count
        self.types = types

class CommentDTO:
    def __init__(self,comment_id: int,commenter_user_id: int,
                 commenter_name: str,commenter_profile_pic: str,
                 commented_at: datetime, comment_content: str,
                 reactions: ReactionDTO, replies_count: int,
                 replies: List["CommentDTO"]):
        self.comment_id = comment_id
        self.commenter_user_id = commenter_user_id
        self.commenter_name = commenter_name
        self.commenter_profile_pic = commenter_profile_pic
        self.commented_at = commented_at
        self.comment_content = comment_content
        self.reactions = reactions
        self.replies_count = replies_count
        self.replies = replies

class PostDetailsDTO:
    def __init__(self,post_id:int, posted_by_user_id:int,
                 posted_by_name: str, posted_by_profile_pic: str,
                 posted_at: datetime, post_content: str,
                 reactions: ReactionDTO, comments: List[CommentDTO],
                 comment_count: int
                 ):
        self.post_id = post_id
        self.posted_by_user_id = posted_by_user_id
        self.posted_by_name = posted_by_name
        self.posted_by_profile_pic = posted_by_profile_pic
        self.posted_at = posted_at
        self.post_content = post_content
        self.reactions = reactions
        self.comments = comments
        self.comment_count = comment_count

class CommentNewDTO:
    def __init__(self,content:str,commented_at:datetime,commented_by:int,post:int,parent_comment:int,comment_id:int):
        self.comment_id = comment_id
        self.content = content
        self.commented_at = commented_at
        self.commented_by = commented_by
        self.post = post
        self.parent_comment = parent_comment


class CommentReplyDTO:
    def __init__(self,comment_id: int,commenter_user_id: int,
                 commenter_name: str,commenter_profile_pic: str,
                 commented_at: datetime, comment_content: str,
                 replies_count: int,
                 replies: List["CommentReplyDTO"]):
        self.comment_id = comment_id
        self.commenter_user_id = commenter_user_id
        self.commenter_name = commenter_name
        self.commenter_profile_pic = commenter_profile_pic
        self.commented_at = commented_at
        self.comment_content = comment_content
        self.replies_count = replies_count
        self.replies = replies

class PostDetailsCommentDTO:
    def __init__(self,post_id:int, posted_by_user_id:int,
                 posted_by_name: str, posted_by_profile_pic: str,
                 posted_at: datetime, comment_content: str,
                  comments: List[CommentReplyDTO],
                 comment_count: int
                 ):
        self.post_id = post_id
        self.posted_by_user_id = posted_by_user_id
        self.posted_by_name = posted_by_name
        self.posted_by_profile_pic = posted_by_profile_pic
        self.commented_at = posted_at
        self.comment_content = comment_content
        self.comments = comments
        self.comment_count = comment_count



