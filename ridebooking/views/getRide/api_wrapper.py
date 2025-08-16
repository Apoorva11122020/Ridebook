from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.ride_detail_storage_implementation import RideDetailsStorageImplementation
from ridebooking.presenters.ride_detail_presenter import RideDetailPresenter
from ridebooking.interactors.get_ride_interactor import GetRideInteractor

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    path_params = kwargs.get("path_params") or {}
    ride_id = path_params.get("ride_id")
    # DSU often passes path params as strings
    try:
        ride_id = int(ride_id)
    except (TypeError, ValueError):
        ride_id = None

    storage = RideDetailsStorageImplementation()
    presenter = RideDetailPresenter()
    interactor = GetRideInteractor(storage=storage)

    return interactor.get_ride_wrapper(ride_id=ride_id, presenter=presenter)