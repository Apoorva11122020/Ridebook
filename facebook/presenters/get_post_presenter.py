from pyexpat.errors import messages

from django.http import JsonResponse
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
class GetPostPresenterImplementation(GetPostPresenterInterface):

    def get_post_details_response(self,post_dto)->JsonResponse:
        reply_mapper = lambda reply: {
            "comment_id": reply.comment_id,
            "commenter": {
                "user_id": reply.commenter_user_id,
                "name": reply.commenter_name,
                "profile_pic": reply.commenter_profile_pic
            },
            "commented_at": reply.commented_at.isoformat(),
            "comment_content": reply.comment_content,
            "reactions": {
                "count": reply.reactions.count,
                "type": reply.reactions.types
            },
            "replies_count": reply.replies_count,
            "replies":reply.replies,
        }

        comment_mapper = lambda comment: {
            "comment_id": comment.comment_id,
            "commenter": {
                "user_id": comment.commenter_user_id,
                "name": comment.commenter_name,
                "profile_pic": comment.commenter_profile_pic
            },
            "commented_at": comment.commented_at.isoformat(),
            "comment_content": comment.comment_content,
            "reactions": {
                "count": comment.reactions.count,
                "type": comment.reactions.types
            },
            "replies_count": comment.replies_count,
            "replies": list(map(reply_mapper, comment.replies))
        }

        comments = list(map(comment_mapper, post_dto.comments))

        body = {
            "post_id": post_dto.post_id,
            "posted_by": {
                "user_id": post_dto.posted_by_user_id,
                "name": post_dto.posted_by_name,
                "profile_pic": post_dto.posted_by_profile_pic
            },
            "posted_at": post_dto.posted_at.isoformat(),
            "post_content": post_dto.post_content,
            "reactions": {
                "count": post_dto.reactions.count,
                "type": post_dto.reactions.types
            },
            "comments": comments,
            "comment_count": post_dto.comment_count
        }

        return JsonResponse(body, status=200)

    def get_post_comments_replies_response(self, post_dto) -> JsonResponse:
        reply_mapper = lambda reply: {
            "comment_id": reply.comment_id,
            "commenter": {
                "user_id": reply.commenter_user_id,
                "name": reply.commenter_name,
                "profile_pic": reply.commenter_profile_pic
            },
            "commented_at": reply.commented_at.isoformat(),
            "comment_content": reply.comment_content,
            "replies_count": reply.replies_count,
            "replies": list(map(reply_mapper, reply.replies)),
        }

        comment_mapper = lambda comment: {
            "comment_id": comment.comment_id,
            "commenter": {
                "user_id": comment.commenter_user_id,
                "name": comment.commenter_name,
                "profile_pic": comment.commenter_profile_pic
            },
            "commented_at": comment.commented_at.isoformat(),
            "comment_content": comment.comment_content,
            "replies_count": comment.replies_count,
            "replies": list(map(reply_mapper, comment.replies))
        }

        comments = list(map(comment_mapper, post_dto.comments))
        print(comments,"comments")

        body = [{
            "post_id": post_dto.post_id,
            "commenter": {
                "user_id": post_dto.posted_by_user_id,
                "name": post_dto.posted_by_name,
                "profile_pic": post_dto.posted_by_profile_pic
            },
            "commented_at":post_dto.commented_at.isoformat(),
            "comment_content":post_dto.comment_content,

            "replies_count":post_dto.comment_count,

            "replies": list(map(reply_mapper, post_dto.comments))
        }]

        print("post_dto.post_id",post_dto.post_id)
        print("Response Body:", body)
        return JsonResponse(body  , status=200,safe=False)



    def get_invalid_post_id_response(self):
        return JsonResponse({"message": "Invalid post ID"}, status=404)

