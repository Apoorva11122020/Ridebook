from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from rest_framework.response import Response
from rest_framework import status

from .validator_class import ValidatorClass
from facebook.presenters.create_post_presenter import CreatePostPresenterImplementation
from facebook.adapters.post_storage import PostStorageImplementation
from facebook.interactors.create_post_interactor import CreatePostInteractor
from facebook.exceptions.custom_exceptions import InvalidPostDataException, PostNotFoundException
from django.http import JsonResponse

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    data = kwargs.get("request_data", {})
    user_id = data.get("user_id")
    content = data.get("content")


    storage = PostStorageImplementation()
    presenter = CreatePostPresenterImplementation()
    interactor = CreatePostInteractor(storage=storage, presenter=presenter)

    try:
        return interactor.create_post(user_id=user_id, content=content)
    except InvalidPostDataException as e:
        return JsonResponse({"error": str(e)}, status=400)
    except PostNotFoundException as e:
        return JsonResponse({"error": str(e)}, status=404)
    except Exception:
        return JsonResponse({"error": "Internal server error"}, status=500)
#