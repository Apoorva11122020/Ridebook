from django.http import JsonResponse
from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.storages.post_storage_implementation import PostStorageImplementation
from facebook.storages.reaction_storage_implementation import ReactionStorageImplementation
from facebook.storages.comment_storage_implementation import CommentStorageImplementation
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.presenters.get_post_presenter import GetPostPresenterImplementation
from facebook.interactors.dtos.post_details_dto import PostDetailsDTO
from facebook.interactors.get_post_interactor import GetPostInteractor
from facebook.exceptions.custom_exceptions import InvalidPostDataException
from facebook.storages.user_storage import UserStorageImplementation



@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):



        post_id=kwargs["path_params" ]['post_id']
        post_storage: PostStorageInterface = PostStorageImplementation()
        presenter: GetPostPresenterInterface = GetPostPresenterImplementation()

        interactor = GetPostInteractor(
            post_storage=post_storage,
            reaction_storage=ReactionStorageImplementation(),
            comment_storage=CommentStorageImplementation(),
            user_storage=UserStorageImplementation(),

        )



        return interactor.get_post_wrapper(post_id=post_id,presenter=presenter)





