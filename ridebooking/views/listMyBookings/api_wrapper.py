from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ...interactors.list_my_bookings_interactor import ListMyBookingsInteractor
from ...presenters.my_bookings_presenter import MyBookingsPresenter
from ...storages.booking_storage_implementation import BookingCreateStorageImplementation


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    request = kwargs.get("request") or (args[0] if args else None)
    user = kwargs.get("user") or getattr(request, "user", None)

    storage = BookingCreateStorageImplementation()
    presenter = MyBookingsPresenter()
    interactor = ListMyBookingsInteractor(storage=storage)

    return interactor.list_my_bookings_wrapper(user=user, presenter=presenter)