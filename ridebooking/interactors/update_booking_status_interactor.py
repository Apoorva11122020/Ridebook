# ridebooking/interactors/update_booking_status_interactor.py
from typing import Optional, Dict, Set
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.storage_interfaces.booking_status_storage_interface import (
    BookingStatusStorageInterface
)
from ridebooking.interactors.presenter_interfaces.update_booking_status_presenter_interface import (
    UpdateBookingStatusPresenterInterface
)

_ALLOWED = {"pending", "confirmed", "cancelled", "declined"}
_ALLOWED_TRANSITIONS = {
    "pending":   {"confirmed", "declined", "cancelled"},
    "confirmed": {"cancelled"},
    "declined":  set(),
    "cancelled": set(),
}

class UpdateBookingStatusInteractor:
    def __init__(self, storage: BookingStatusStorageInterface):
        self.storage = storage

    @staticmethod
    def _valid_id(v) -> bool:
        return isinstance(v, int) and v > 0

    def execute(
        self,
        booking_id: int,
        new_status: str,
        cancellation_reason: Optional[str],
        presenter: UpdateBookingStatusPresenterInterface
    ):
        if not self._valid_id(booking_id):
            return presenter.present_invalid_booking_id()

        if new_status not in _ALLOWED:
            return presenter.present_invalid_status("Unsupported status")

        current = self.storage.get_current_status(booking_id)
        if current is None:
            return presenter.present_not_found()

        if new_status not in _ALLOWED_TRANSITIONS.get(current, set()):
            return presenter.present_invalid_status(
                f"Cannot transition from '{current}' to '{new_status}'"
            )

        updated = self.storage.update_status(booking_id, new_status, cancellation_reason)
        if updated is None:
            return presenter.present_not_found()

        return presenter.present_success(updated)
