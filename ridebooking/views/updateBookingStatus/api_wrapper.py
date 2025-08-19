from dsu.dsu_gen.openapi.decorator.interface_decorator import \
    validate_decorator
from .validator_class import ValidatorClass
from ridebooking.storages.booking_status_storage_implementation import UpdateBookingStatusStorageImplementation
from ridebooking.presenters.update_booking_status_presenter import UpdateBookingStatusPresenter
from ridebooking.interactors.update_booking_status_interactor import UpdateBookingStatusInteractor



@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(args,**kwargs):
    # body = kwargs.get("request_data") or {}
    # booking_id = body.get("booking_id")
    # new_status = (body.get("status"))
    # cancellation_reason = body.get("cancellation_reason")
    request = kwargs.get("request")
    body = kwargs.get("request_data") or {}

    booking_id = (kwargs.get("path_params") or {}).get("booking_id")

    if booking_id is None and request and getattr(request, "resolver_match", None):
        booking_id = request.resolver_match.kwargs.get("booking_id")

    if booking_id is None:
        booking_id = kwargs.get("booking_id")

    presenter = UpdateBookingStatusPresenter()
    try:
        booking_id = int(booking_id)
        if booking_id <= 0:
            raise ValueError
    except Exception:
        return presenter.present_invalid_booking_id()  # your 400 response

    new_status = body.get("status")
    cancellation_reason = body.get("cancellation_reason")


    storage = UpdateBookingStatusStorageImplementation()
    presenter = UpdateBookingStatusPresenter()
    interactor = UpdateBookingStatusInteractor(storage=storage)

    return interactor.update_booking_status_wrapper(
        booking_id=booking_id,
        new_status=new_status,
        cancellation_reason=cancellation_reason,
        presenter=presenter,
    )