from typing import Optional
from ridebooking.interactors.storage_interfaces.ride_detail_storage_interface import RideDetailStorageInterface
from ridebooking.interactors.presenter_interfaces.ride_detail_presenter_interface import RideDetailPresenterInterface
from ridebooking.interactors.dtos.ride_dtos import RideDTO
from ridebooking.constants.constants import RIDE_ID_MIN_VALUE
from ridebooking.constants.exception_messages import RIDE_ID_INVALID_MESSAGE

class GetRideInteractor:
    def __init__(self, storage: RideDetailStorageInterface):
        self.storage = storage

    def get_ride_wrapper(self, ride_id: Optional[int], presenter: RideDetailPresenterInterface):
        try:
            self._validate_ride_id(ride_id)
            
            ride = self.get_ride(ride_id=ride_id)
            if not ride:
                return presenter.present_not_found()
            return presenter.present_ride(ride)
        except ValueError:
            return presenter.present_invalid_ride_id()

    def get_ride(self, ride_id: int) -> Optional[RideDTO]:
        return self.storage.fetch_ride_detail(ride_id=ride_id)

    @staticmethod
    def _validate_ride_id(ride_id: Optional[int]) -> None:
        if not isinstance(ride_id, int) or ride_id < RIDE_ID_MIN_VALUE:
            raise ValueError(RIDE_ID_INVALID_MESSAGE)
