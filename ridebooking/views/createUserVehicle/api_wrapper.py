from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.presenters.vehicle_presenter import VehiclePresenter
from ridebooking.storages.vehicle_storage_implementation import VehicleStorageImplementation
from ridebooking.interactors.create_user_vehicle_interactor import CreateUserVehicleInteractor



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
    except ValueError:
        return None
    return n if n > 0 else None

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    body = kwargs.get("request_data") or {}
    qp = kwargs.get("query_params")
    if qp is None:
        qp = request.GET  # QueryDict fallback

    user_id = _to_positive_int_or_none(qp.get("user_id") or body.get("user_id"))

    vehicle_id = _to_positive_int_or_none(body.get("vehicle_id"))
    vehicle_number = _first(body.get("vehicle_number"))
    brand = _first(body.get("brand"))
    model = _first(body.get("model"))

    storage = VehicleStorageImplementation()
    presenter = VehiclePresenter()
    interactor = CreateUserVehicleInteractor(storage=storage)

    return interactor.create_user_vehicle_wrapper(
        user_id=user_id,
        vehicle_id=vehicle_id,
        vehicle_number=vehicle_number,
        brand=brand,
        model=model,
        presenter=presenter,
    )