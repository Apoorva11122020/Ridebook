# ridebooking/interactors/update_booking_status_interactor.py
from typing import Optional, Dict, Set
from ridebooking.interactors.dtos.booking_list_dtos import BookingItemDTO
from ridebooking.interactors.storage_interfaces.booking_status_storage_interface import (
    BookingStatusStorageInterface
)
from ridebooking.interactors.presenter_interfaces.update_booking_status_presenter_interface import (
    UpdateBookingStatusPresenterInterface
)
from ridebooking.constants.enum import BookingStatus
from ridebooking.constants.constants import RIDE_ID_MIN_VALUE
from ridebooking.constants.exception_messages import (
    BOOKING_STATUS_INVALID_MESSAGE, BOOKING_STATUS_TRANSITION_INVALID_MESSAGE, BOOKING_ID_INVALID_MESSAGE
)

class UpdateBookingStatusInteractor:
    def __init__(self, storage: BookingStatusStorageInterface):
        self.storage = storage

    def update_booking_status_wrapper(
        self,
        booking_id: int,
        new_status: str,
        cancellation_reason: Optional[str],
        presenter: UpdateBookingStatusPresenterInterface
    ):
        try:
            self._validate_request_body(booking_id=booking_id, new_status=new_status)
            
            current = self.storage.get_current_status(booking_id)
            if current is None:
                return presenter.present_not_found()

            self._validate_status_transition(current=current, new_status=new_status)

            updated = self.storage.update_status(booking_id, new_status, cancellation_reason)
            if updated is None:
                return presenter.present_not_found()

            return presenter.present_success(updated)
        except ValueError as e:
            return presenter.present_invalid_status(str(e))

    def _validate_request_body(self, booking_id: int, new_status: str) -> None:
        self._validate_booking_id(booking_id)
        self._validate_status(new_status)

    @staticmethod
    def _validate_booking_id(booking_id: int) -> None:
        if not isinstance(booking_id, int) or booking_id < RIDE_ID_MIN_VALUE:
            raise ValueError(BOOKING_ID_INVALID_MESSAGE)

    @staticmethod
    def _validate_status(status: str) -> None:
        allowed_statuses = {status.value for status in BookingStatus}
        if status not in allowed_statuses:
            raise ValueError(BOOKING_STATUS_INVALID_MESSAGE)

    @staticmethod
    def _validate_status_transition(current: str, new_status: str) -> None:
        allowed_transitions = {
            BookingStatus.PENDING.value: {BookingStatus.CONFIRMED.value, BookingStatus.DECLINED.value, BookingStatus.CANCELLED.value},
            BookingStatus.CONFIRMED.value: {BookingStatus.CANCELLED.value},
            BookingStatus.DECLINED.value: set(),
            BookingStatus.CANCELLED.value: set(),
        }
        
        if new_status not in allowed_transitions.get(current, set()):
            raise ValueError(BOOKING_STATUS_TRANSITION_INVALID_MESSAGE.format(
                current=current, new_status=new_status
            ))
