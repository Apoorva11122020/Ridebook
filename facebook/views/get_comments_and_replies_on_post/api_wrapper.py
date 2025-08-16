from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from facebook.interactors.storage_interfaces.post_storage_interface import PostStorageInterface
from facebook.storages.post_storage_implementation import PostStorageImplementation
from facebook.storages.reaction_storage_implementation import ReactionStorageImplementation
from facebook.storages.comment_storage_implementation import CommentStorageImplementation
from facebook.interactors.presenter_interfaces.get_post_presenter_interface import GetPostPresenterInterface
from facebook.presenters.get_post_presenter import GetPostPresenterImplementation
from facebook.storages.user_storage import UserStorageImplementation
from ...interactors.get_comment_replies_interactor import GetCommentRepliesInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    post_id = kwargs["path_params"]['post_id']
    post_storage: PostStorageInterface = PostStorageImplementation()
    presenter: GetPostPresenterInterface = GetPostPresenterImplementation()

    interactor = GetCommentRepliesInteractor(
        post_storage=post_storage,
        comment_storage=CommentStorageImplementation(),
        user_storage=UserStorageImplementation(),
    )
    print('post_id-----------', type(post_id))
    return interactor.get_post_wrapper(post_id=post_id, presenter=presenter)