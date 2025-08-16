from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ...interactors.list_user_vehicles_interactor import ListUserVehiclesInteractor
from ...presenters.vehicle_presenter import VehiclePresenter
from ...storages.vehicle_storage_implementation import VehicleStorageImplementation


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    query=kwargs.get("query_params") or {}
    user_id=(query.get("user_id"))
    storage=VehicleStorageImplementation()
    presenter=VehiclePresenter()
    interactor=ListUserVehiclesInteractor(storage=storage)

    return interactor.list_user_vehicles_wrapper(user_id=user_id,presenter=presenter)