from ...interactors.create_vehicle_interactor import CreateVehicleInteractor
from ...presenters.vehicle_presenter import VehiclePresenter
from ...storages.vehicle_storage_implementation import VehicleStorageImplementation

from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    data=kwargs.get("request_data") or {}
    name=data.get("name")
    category=data.get("category")
    car_type=data.get("car_type",None)

    storage=VehicleStorageImplementation()
    presenter=VehiclePresenter()
    interactor=CreateVehicleInteractor(vehicle_storage=storage)

    return interactor.create_vehicle_wrapper(


        name=name,
        category=category,
        car_type=car_type,
        presenter=presenter
    )
