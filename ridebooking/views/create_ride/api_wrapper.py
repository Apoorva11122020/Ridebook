from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass


from ridebooking.storages.ride_storage_implementation import RideStorageImplementation
from ridebooking.storages.vehicle_storage_implementation import VehicleStorageImplementation
from ridebooking.storages.user_storage_implementation import UserStorageImplementation
from ridebooking.presenters.ride_presenter import RidePresenter
from ridebooking.interactors.create_ride_interactor import CreateRideInteractor
from ...interactors.dtos.ride_dtos import CreateRideParametersDTO


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs['request_data']

    user_id = str(kwargs["user"].user_id)

    from_location = body['from_location']
    to_location = body['to_location']
    departure_datetime = body['departure_datetime']
    expected_arrival_time = body['expected_arrival_time']
    price_per_seat = body['price_per_seat']
    available_seats = body['available_seats']
    preferences_list = body['preferences'] or []
    user_vehicle_id = body['user_vehicle_id']
    special_instructions = body.get('special_instructions')

    ride_storage = RideStorageImplementation()
    vehicle_storage = VehicleStorageImplementation()
    user_storage = UserStorageImplementation()
    presenter = RidePresenter()
    interactor = CreateRideInteractor(ride_storage=ride_storage, vehicle_storage=vehicle_storage, user_storage=user_storage)

    return interactor.create_ride_wrapper(
        CreateRideParametersDTO(
            user_id=user_id,
            from_location=from_location,
            to_location=to_location,
            departure_datetime=departure_datetime,
            expected_arrival_time=expected_arrival_time,
            price_per_seat=price_per_seat,
            available_seats=available_seats,
            preferences_list=preferences_list,
            user_vehicle_id=user_vehicle_id,
            special_instructions=special_instructions),
        presenter=presenter,
    )
