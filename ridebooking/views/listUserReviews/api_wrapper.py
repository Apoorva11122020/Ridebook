# ridebooking/build/view_environments/users_listUserReviews/listUserReviews.py
from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.review_storage_implementation import ReviewStorageImplementation
from ridebooking.presenters.review_presenter import ReviewPresenter
from ridebooking.interactors.list_user_reviews_interactor import ListUserReviewsInteractor

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    body = kwargs.get("request_data") or {}
    user_id = (body.get("user_id"))

    storage = ReviewStorageImplementation()
    presenter = ReviewPresenter()
    interactor = ListUserReviewsInteractor(storage=storage)
    return interactor.list_user_reviews_wrapper(user_id=user_id, presenter=presenter)
