from django.http import JsonResponse, HttpResponse
from ridebooking.interactors.dtos.user_dto import AuthTokensDTO, UserDTO
from ridebooking.interactors.presenter_interfaces.user_presenter_interface import UserPresenterInterface


class UserPresenter(UserPresenterInterface):
    def present_user_registered(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        body = {
            "access_token": auth_tokens.access_token,
            "refresh_token": auth_tokens.refresh_token
        }
        return JsonResponse(body, safe=False, status=201)

    def present_user_logged_in(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        body = {
            "access_token": auth_tokens.access_token,
            "refresh_token": auth_tokens.refresh_token
        }
        return JsonResponse(body, safe=False, status=200)

    def present_token_refreshed(self, auth_tokens: AuthTokensDTO) -> HttpResponse:
        body = {
            "access_token": auth_tokens.access_token,
            "refresh_token": auth_tokens.refresh_token
        }
        return JsonResponse(body, safe=False, status=200)

    def present_invalid_input(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400,
        )

    def present_invalid_credentials(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 401, "message": message, "details": None}},
            status=401,
        )

    def present_invalid_refresh_token(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 401, "message": message, "details": None}},
            status=401,
        )

    def present_user_already_exists(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400,
        )

    def present_user(self, user: UserDTO) -> HttpResponse:
        payload = {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at,  # DjangoJSONEncoder will ISO-format
        }
        return JsonResponse(payload, status=200)

    def present_unauthenticated(self) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 401, "message": "Authentication required"}},
            status=401,
        )

    def present_not_found(self) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 404, "message": "User not found"}},
            status=404,
        )