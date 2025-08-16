from django.http import HttpResponse, JsonResponse

from facebook.interactors.presenter_interfaces.create_post_presenter_interface import CreatePostPresenterInterface

class CreatePostPresenterImplementation(CreatePostPresenterInterface):

    def get_create_post_response(self, post_dto) -> JsonResponse:
        body = {
            "post_id": post_dto.id,
            "content": post_dto.content,
            "posted_at": (
                post_dto.posted_at.isoformat()
                if hasattr(post_dto.posted_at,"isoformat")
                else str(post_dto.posted_at)
            ),
            "posted_by": {
                "user_id": post_dto.user_id,
                "username": post_dto.username
            },
            "message": "Post created successfully"
        }
        return JsonResponse(body, status=201)

