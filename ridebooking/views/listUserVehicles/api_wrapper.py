

from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.presenters.vehicle_presenter import VehiclePresenter
from ridebooking.storages.vehicle_storage_implementation import VehicleStorageImplementation
from ridebooking.interactors.list_user_vehicles_interactor import ListUserVehiclesInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):

    body = kwargs.get("request_data") or {}

    user_id = kwargs["user"].user_id
    storage=VehicleStorageImplementation()
    presenter=VehiclePresenter()
    interactor=ListUserVehiclesInteractor(storage=storage)

    return interactor.list_user_vehicles_wrapper(user_id=user_id,presenter=presenter)