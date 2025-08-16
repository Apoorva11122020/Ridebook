# from facebook.exceptions.custom_exceptions import PostNotFoundException, InvalidPostDataException
# from facebook.interactors.dtos.post_dto import PostDTO
# from facebook.models.PostModel import Post
# from facebook.models.UserModel import User
# from facebook.models.CommentModel import Comment
# from facebook.interactors.dtos.post_details_dto import PostDetailsDTO,CommentDTO,ReactionDTO
# from django.db.models import Prefetch
# from facebook.interactors.storage_interfaces.post_details_storage_interface import PostDetailsStorageInterface
#
#
# class PostStorageImplementation(PostDetailsStorageInterface):
#
#     def create_post(self, user_id: int, content: str) -> PostDTO:
#         try:
#             user = User.objects.get(id=user_id)
#         except User.DoesNotExist:
#             raise PostNotFoundException("user does not exist")
#
#         post=Post.objects.create(posted_by=user,content=content)
#         return PostDTO(
#             id=post.id,
#             content=post.content,
#             posted_at=post.posted_at,
#             user_id=user_id,
#             username=user.name
#         )
#
#
#
#     def get_post_details(self, post_id: int) -> PostDetailsDTO:
#         try:
#             post = (
#                 Post.objects
#                 .select_related('posted_by')
#                 .prefetch_related(
#                     'reactions_set',
#                     Prefetch(
#                         'comment_set',
#                         queryset=(
#                             Comment.objects
#                             .filter(parent_comment__isnull=True)
#                             .select_related('commented_by')
#                             .prefetch_related(
#                                 'reactions_set',
#                                 'comment_set'
#                             )
#                             .order_by('commented_at')
#                         )
#                     )
#                 )
#                 .get(id=post_id)
#             )
#         except Post.DoesNotExist:
#             raise InvalidPostDataException(f"Post {post_id} not found")
#
#         pr_qs = post.reactions_set.filter(comment__isnull=True)
#         post_reaction_dto = ReactionDTO(
#             count=pr_qs.count(),
#             types=list(set(pr_qs.values_list('reaction', flat=True)))
#         )
#
#         reply_mapper = lambda r: CommentDTO(
#             comment_id=r.id,
#             commenter_user_id=r.commented_by.id,
#             commenter_name=r.commented_by.name,
#             commenter_profile_pic=r.commented_by.profile_pic,
#             commented_at=r.commented_at,
#             comment_content=r.content,
#             reactions=ReactionDTO(
#                 count=r.reactions_set.count(),
#                 types=list(set(r.reactions_set.values_list('reaction', flat=True)))
#             ),
#             replies_count=0,
#             replies=[]
#         )
#
#         comment_mapper = lambda c: CommentDTO(
#             comment_id=c.id,
#             commenter_user_id=c.commented_by.id,
#             commenter_name=c.commented_by.name,
#             commenter_profile_pic=c.commented_by.profile_pic,
#             commented_at=c.commented_at,
#             comment_content=c.content,
#             reactions=ReactionDTO(
#                 count=c.reactions_set.count(),
#                 types=list(set(c.reactions_set.values_list('reaction', flat=True)))
#             ),
#             replies_count=c.comment_set.count(),
#             replies=list(map(reply_mapper, c.comment_set.all()))
#         )
#
#         comments = list(map(comment_mapper, post.comment_set.all()))
#
#         return PostDetailsDTO(
#             post_id=post.id,
#             posted_by_user_id=post.posted_by.id,
#             posted_by_name=post.posted_by.name,
#             posted_by_profile_pic=post.posted_by.profile_pic,
#             posted_at=post.posted_at,
#             post_content=post.content,
#             reactions=post_reaction_dto,
#             comments=comments,
#             comments_count=len(comments)
#         )
#
#
#
#
