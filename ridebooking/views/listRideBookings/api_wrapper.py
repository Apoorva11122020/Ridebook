from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.ride_bookings_storage_implementation import RideBookingsStorageImplementation
from ridebooking.presenters.ride_booking_presenter import RideBookingsPresenter
from ridebooking.interactors.list_ride_bookings_interactor import ListRideBookingsInteractor


# def _first(v, default=None):
#     if isinstance(v, (list, tuple)):
#         return v[0] if v else default
#     return v if v is not None else default
#
# def _to_pos_int(v):
#     v = _first(v)
#     if v is None:
#         return None
#     s = str(v).strip().rstrip("/")  # be lenient with trailing slash
#     try:
#         n = int(s)
#         return n if n > 0 else None
#     except (TypeError, ValueError):
#         return None


@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    path_params = kwargs.get("path_params") or {}
    ride_id = path_params.get("ride_id")

    presenter = RideBookingsPresenter()
    if not ride_id:
        return presenter.present_invalid_ride_id()

    storage = RideBookingsStorageImplementation()
    interactor = ListRideBookingsInteractor(storage=storage)
    return interactor.list_ride_bookings_wrapper(ride_id=ride_id, presenter=presenter)
