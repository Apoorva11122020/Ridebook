from django.core.exceptions import ObjectDoesNotExist
from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.review_storage_implementation import ReviewStorageImplementation
from ridebooking.presenters.review_presenter import ReviewPresenter
from ridebooking.interactors.create_review_interactor import CreateReviewInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):

    body = kwargs.get("request_data") or {}

    reviewer_user_id = kwargs["user"].user_id
    print(f"user_id: {reviewer_user_id}")

    ride_id = (body.get("ride_id"))

    rating = (body.get("rating"))
    comment = (body.get("comment"))

    storage = ReviewStorageImplementation()
    presenter = ReviewPresenter()
    interactor = CreateReviewInteractor(storage=storage)


    reviewee_user_id = storage.get_rider_user_id_for_ride(ride_id)


    return interactor.create_review_wrapper(
        reviewer_user_id=reviewer_user_id,
        ride_id=ride_id,
        reviewee_user_id=reviewee_user_id,
        rating=rating if rating is not None else 0,
        comment=comment,
        presenter=presenter,
    )
