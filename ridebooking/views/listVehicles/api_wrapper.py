from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ...interactors.get_list_vehicles_interactor import GetListVehicleInteractor
from ...storages.vehicle_storage_implementation import VehicleStorageImplementation
from ...presenters.vehicle_presenter import VehiclePresenter

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    storage= VehicleStorageImplementation()
    presenter=VehiclePresenter()

    interactor=GetListVehicleInteractor(vehicle_storage=storage)
    return interactor.get_list_vehicles_wrapper(presenter=presenter)








































