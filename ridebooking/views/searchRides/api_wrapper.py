from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from datetime import datetime

from ridebooking.storages.ride_search_storage_implementation import RideSearchStorageImplementation
from ridebooking.presenters.ride_search_presenter import RideSearchPresenter
from ridebooking.interactors.search_rides_interactor import SearchRidesInteractor
from ...storages.review_storage_implementation import ReviewStorageImplementation
from ...storages.ride_preferences_storage_implementation import RidePreferencesStorageImplementation
from ...storages.vehicle_storage_implementation import VehicleStorageImplementation


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    body = kwargs.get("request_data") or {}

    from_location = body["from_location"]
    to_location = body["to_location"]
    ride_date = body["date"]
    vehicle_category = body.get("vehicle_category")
    preferences = body.get("preferences") or []

    ride_storage = RideSearchStorageImplementation()
    presenter = RideSearchPresenter()
    interactor = SearchRidesInteractor(
        ride_storage=ride_storage,
        pref_storage=RidePreferencesStorageImplementation(),
        user_vehicle_storage=VehicleStorageImplementation(),
        review_storage=ReviewStorageImplementation()
    )

    return interactor.search_rides_wrapper(
        from_location=from_location,
        to_location=to_location,
        ride_date=ride_date,
        vehicle_category=vehicle_category,
        preferences=list(preferences),
        presenter=presenter,
    )