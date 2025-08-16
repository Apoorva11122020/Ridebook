from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from datetime import datetime

from ridebooking.storages.ride_search_storage_implementation import RideSearchStorageImplementation
from ridebooking.presenters.ride_search_presenter import RideSearchPresenter
from ridebooking.interactors.search_rides_interactor import SearchRidesInteractor

def _first(v, default=None):
    if isinstance(v, (list, tuple)):
        return v[0] if v else default
    return v if v is not None else default

def _parse_date(s):
    s = _first(s)
    if not s:
        return None
    try:
        # accepts "2025-08-15"
        return datetime.strptime(str(s), "%Y-%m-%d").date()
    except ValueError:
        return None

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    body = kwargs.get("request_data") or {}

    from_location = _first(body.get("from_location"))
    to_location = _first(body.get("to_location"))
    ride_date = _parse_date(body.get("date"))
    vehicle_category = _first(body.get("vehicle_category"))
    preferences = body.get("preferences") or []

    storage = RideSearchStorageImplementation()
    presenter = RideSearchPresenter()
    interactor = SearchRidesInteractor(storage=storage)

    return interactor.search_rides_wrapper(
        from_location=from_location,
        to_location=to_location,
        ride_date=ride_date,
        vehicle_category=vehicle_category,
        preferences=list(preferences),
        presenter=presenter,
    )