from dsu.dsu_gen.openapi.decorator.interface_decorator import validate_decorator
from .validator_class import ValidatorClass

from ridebooking.storages.booking_list_storage_implementation import BookingListStorageImplementation
from ridebooking.presenters.booking_list_presenter import BookingListPresenter
from ridebooking.interactors.get_bookings_by_status_interactor import GetBookingsByStatusInteractor

def _to_pos_int(v):
    try:
        n = int(str(v).strip())
        return n if n > 0 else None
    except Exception:
        return None

@validate_decorator(validator_class=ValidatorClass)
def api_wrapper(request, *args, **kwargs):
    qp = kwargs.get("query_params") or request.GET
    user_id = _to_pos_int(qp.get("user_id"))

    storage = BookingListStorageImplementation()
    presenter = BookingListPresenter()
    interactor = GetBookingsByStatusInteractor(storage)

    return interactor.get_grouped_bookings_wrapper(user_id=user_id, presenter=presenter)
