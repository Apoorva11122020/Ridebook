from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from django.utils import timezone
from datetime import datetime
from decimal import Decimal

from ridebooking.storages.ride_storage_implementation import RideStorageImplementation
from ridebooking.presenters.ride_presenter import RidePresenter
from ridebooking.interactors.create_ride_interactor import CreateRideInteractor

def _first(v, default=None):
    if isinstance(v, (list, tuple)):
        return v[0] if v else default
    return v

def _to_positive_int_or_none(v):
    v = _first(v)
    if v is None:
        return None
    s = str(v).strip()
    if s.endswith("/"):
        s = s[:-1]
    if not s:
        return None
    try:
        n = int(s)
        return n if n > 0 else None
    except ValueError:
        return None

def _parse_dt_naive(s):
    """Parse ISO or 'YYYY-MM-DD HH:MM:SS' and return NAIVE datetime (USE_TZ=False safe)."""
    if s is None:
        return None
    s = str(s)
    if "Z" in s:
        s = s.replace("Z", "+00:00")
    # Try ISO first (handles offsets)
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        # Fallback to 'YYYY-MM-DD HH:MM:SS'
        dt = datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
    # Make naive if aware
    return timezone.make_naive(dt) if timezone.is_aware(dt) else dt

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    qp = kwargs.get("query_params") or request.GET

    user_id = _to_positive_int_or_none(qp.get("user_id"))

    from_location = _first(body.get("from_location"))
    to_location = _first(body.get("to_location"))
    departure_datetime = _parse_dt_naive(_first(body.get("departure_datetime")))
    expected_arrival_time = _parse_dt_naive(_first(body.get("expected_arrival_time")))
    price_per_seat = str(_first(body.get("price_per_seat")))
    available_seats = _to_positive_int_or_none(_first(body.get("available_seats"))) or 0
    preferences_list = body.get("preferences") or []

    veh = body.get("vehicle_details") or {}
    vehicle_name = _first(veh.get("name"))
    vehicle_category = _first(veh.get("category"))
    vehicle_car_type = _first(veh.get("car_type"))
    vehicle_number = _first(veh.get("vehicle_number"))

    special_instructions = _first(body.get("special_instructions"))

    storage = RideStorageImplementation()
    presenter = RidePresenter()
    interactor = CreateRideInteractor(storage=storage)

    return interactor.create_ride_wrapper(
        user_id=user_id,
        from_location=from_location,
        to_location=to_location,
        departure_datetime=departure_datetime,
        expected_arrival_time=expected_arrival_time,
        price_per_seat=price_per_seat,
        available_seats=available_seats,
        preferences_list=preferences_list,
        vehicle_name=vehicle_name,
        vehicle_category=vehicle_category,
        vehicle_car_type=vehicle_car_type,
        vehicle_number=vehicle_number,
        special_instructions=special_instructions,
        presenter=presenter,
    )
