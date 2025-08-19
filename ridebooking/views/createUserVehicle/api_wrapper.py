from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.presenters.vehicle_presenter import VehiclePresenter
from ridebooking.storages.vehicle_storage_implementation import VehicleStorageImplementation
from ridebooking.interactors.create_user_vehicle_interactor import CreateUserVehicleInteractor


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs['request_data']

    user_id = str(kwargs["user"].user_id)
    vehicle_id = body['vehicle_id']
    vehicle_number = body['vehicle_number']

    storage = VehicleStorageImplementation()
    presenter = VehiclePresenter()
    interactor = CreateUserVehicleInteractor(storage=storage)

    return interactor.create_user_vehicle_wrapper(
        user_id=user_id,
        vehicle_id=vehicle_id,
        vehicle_number=vehicle_number,
        presenter=presenter,
    )