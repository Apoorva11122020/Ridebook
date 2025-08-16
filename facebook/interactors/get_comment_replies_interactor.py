from facebook.exceptions.custom_exceptions import InvalidPostId
from facebook.interactors.dtos.post_details_dto import CommentReplyDTO,PostDetailsCommentDTO
from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
from facebook.models.CommentModel import Comment

class GetCommentRepliesInteractor:
    def __init__(self,
                 post_storage: PostStorageInterface,
                 comment_storage: CommentStorageInterface,
                 user_storage: UserStorageInterface,
                 ):
        self.post_storage = post_storage
        self.comment_storage = comment_storage
        self.user_storage = user_storage



    def get_post_wrapper(self,post_id:int,presenter:GetPostPresenterInterface):
        try:
            get_post_details=self.get_post_details(post_id)
            return presenter.get_post_comments_replies_response(get_post_details)
        except InvalidPostId:
            return presenter.get_invalid_post_id_response()
        except Exception as err:
            print('error----------------------:', err)

    def get_post_details(self, post_id: int):
        post = self.post_storage.fetch_post(post_id)
        user_details= self.user_storage.fetch_user_details(post.posted_by)
        comments = self.comment_storage.fetch_post_comments(post_id)
        comment_replies=self.comment_storage.fetch_comment_replies(post_id)

        print('post details',post.id)
        print("comment_replies",comment_replies)
        replies_dto = [CommentReplyDTO(
            comment_id=reply.comment_id,
            commenter_user_id=reply.commented_by,
            commenter_name=user_details.name,
            commenter_profile_pic=user_details.profile_pic,
            commented_at=reply.commented_at,
            comment_content=reply.content,
            replies_count=0,
            replies=[],
        ) for reply in comment_replies]

        comments_dto = [
            CommentReplyDTO(
                comment_id=comm.comment_id,
                commenter_user_id=post.posted_by,
                commenter_name=user_details.name,
                commenter_profile_pic=user_details.profile_pic,
                commented_at=comm.commented_at,
                comment_content=comm.content,
                replies_count= Comment.objects.filter(parent_comment=comm.comment_id).count(),
                replies=replies_dto,
            ) for comm in comments
        ]
        print("testpppppppppp")
        print('post.posted_by', post.posted_by)
        print('post.id', post.id)
        print('commets_dto', comments_dto)
        post_dto = PostDetailsCommentDTO(
            post_id=post.id,
            posted_by_user_id=post.posted_by,
            posted_by_name=user_details.name,
            posted_by_profile_pic=user_details.profile_pic,
            posted_at=post.posted_at,
            comment_content=post.content,
            comments=comments_dto,
            comment_count=Comment.objects.filter(parent_comment=post.id).count(),
        )
        print('post_dto---------------------', post_dto.comment_content)
        return post_dto




















#from facebook.interactors.dtos.post_details_dto import CommentReplyDTO
# from facebook.interactors.presenter_interfaces.comment_presenter_interface import CommentPresenterInterface
#
# from facebook.interactors.storage_interfaces.user_storage_interface import UserStorageInterface
#
# from facebook.interactors.storage_interfaces.comment_storage_interface import CommentStorageInterface
#
# from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
# from facebook.models.CommentModel import Comment
#
#
# class GetCommentRepliesInteractor:
#     def __init__(self,
#                  post_storage: PostStorageInterface,
#                  comment_storage: CommentStorageInterface,
#                  user_storage: UserStorageInterface):
#         self.post_storage = post_storage
#         self.comment_storage = comment_storage
#         self.user_storage = user_storage
#
#     def get_comment_replies_wrapper(self,post_id,presenter=CommentPresenterInterface):
#         try:
#             get_comment_replies = self.get_comment_replies(post_id)
#             return presenter.present_comments_and_replies_response(get_comment_replies)
#         except:
#             return presenter.get_invalid_post_id_response()
#
#
#     def get_comment_replies(self,post_id:int):
#         post = self.post_storage.fetch_post(post_id)
#         user_details = self.user_storage.fetch_user_details(post.posted_by)
#         comments = self.comment_storage.fetch_post_comments(post_id)
#         comment_replies = self.comment_storage.fetch_comment_replies(post_id)
#
#         replies_dtos = [CommentReplyDTO(
#             comment_id=reply.comment_id,
#             commenter_user_id=reply.commented_by,
#             commenter_name=user_details.name,
#             commenter_profile_pic=user_details.profile_pic,
#             commented_at=reply.commented_at,
#             comment_content=reply.content,
#             replies_count=0,
#             replies=[],
#         ) for reply in comment_replies]
#
#         comments_dtos = [
#             CommentReplyDTO(
#                 comment_id=comm.comment_id,
#                 commenter_user_id=post.posted_by,
#                 commenter_name=user_details.name,
#                 commenter_profile_pic=user_details.profile_pic,
#                 commented_at=comm.commented_at,
#                 comment_content=comm.content,
#                 replies_count=Comment.objects.filter(parent_comment=comm.comment_id).count(),
#                 replies=replies_dtos
#             ) for comm in comments
#         ]
#         return comments_dtos
#
#
#