from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.review_storage_implementation import ReviewStorageImplementation
from ridebooking.presenters.review_presenter import ReviewPresenter
from ridebooking.interactors.create_review_interactor import CreateReviewInteractor

def _first(v, default=None):
    if isinstance(v, (list, tuple)):
        return v[0] if v else default
    return v if v is not None else default

def _to_int_or_none(v):
    v = _first(v)
    try:
        return int(v)
    except (TypeError, ValueError):
        return None

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    qp = kwargs.get("query_params") or request.GET

    reviewer_user_id = _to_int_or_none(qp.get("user_id"))                # reviewer from query
    ride_id = _to_int_or_none(body.get("ride_id"))
    reviewee_user_id = _to_int_or_none(body.get("reviewee_user_id"))
    rating = _to_int_or_none(body.get("rating"))
    comment = _first(body.get("comment"))

    storage = ReviewStorageImplementation()
    presenter = ReviewPresenter()
    interactor = CreateReviewInteractor(storage=storage)

    return interactor.create_review_wrapper(
        reviewer_user_id=reviewer_user_id,
        ride_id=ride_id,
        reviewee_user_id=reviewee_user_id,
        rating=rating if rating is not None else 0,
        comment=comment,
        presenter=presenter,
    )
