# ridebooking/build/view_environments/bookings/createBooking/createBooking.py
from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.booking_storage_implementation import BookingCreateStorageImplementation
from ridebooking.presenters.booking_presenter import BookingCreatePresenter
from ridebooking.interactors.create_booking_interactor import CreateBookingInteractor

def _first(v, default=None):
    if isinstance(v, (list, tuple)):
        return v[0] if v else default
    return v if v is not None else default

def _to_pos_int(v):
    try:
        n = int(v)
        return n if n > 0 else None
    except (TypeError, ValueError):
        return None

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    qp = kwargs.get("query_params") or request.GET

    # per your pattern: take acting user from query param (security: [])
    passenger_user_id = _to_pos_int(qp.get("user_id"))

    ride_id = _to_pos_int(_first(body.get("ride_id")))
    seats_booked = _to_pos_int(_first(body.get("seats_booked")))

    storage = BookingCreateStorageImplementation()
    presenter = BookingCreatePresenter()
    interactor = CreateBookingInteractor(storage=storage)

    return interactor.create_booking_wrapper(
        ride_id=ride_id,
        passenger_user_id=passenger_user_id,
        seats_booked=seats_booked,
        presenter=presenter,
    )
