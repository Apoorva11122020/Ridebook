from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.storages.booking_status_storage_implementation import UpdateBookingStatusStorageImplementation
from ridebooking.presenters.update_booking_status_presenter import UpdateBookingStatusPresenter
from ridebooking.interactors.update_booking_status_interactor import UpdateBookingStatusInteractor

def _first(v):
    if isinstance(v, (list, tuple)):
        return v[0] if v else None
    return v

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(*args, **kwargs):
    path_params = kwargs.get("path_params") or {}
    booking_id = path_params.get("booking_id") or kwargs.get("booking_id")

    # body
    body = kwargs.get("request_data") or {}
    new_status = _first(body.get("status"))
    cancellation_reason = body.get("cancellation_reason")

    storage = UpdateBookingStatusStorageImplementation()
    presenter = UpdateBookingStatusPresenter()
    interactor = UpdateBookingStatusInteractor(storage=storage)

    return interactor.execute(
        booking_id=booking_id,
        new_status=new_status,
        cancellation_reason=cancellation_reason,
        presenter=presenter,
    )