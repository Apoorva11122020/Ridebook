from typing import List
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import UserVehicleDetailDTO, \
    VehicleStorageInterface
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface
from ridebooking.exceptions.custom_exceptions import InvalidUserVehicleQuery

class ListUserVehiclesInteractor:
    def __init__(self, storage:VehicleStorageInterface):
        self.storage = storage

    def list_user_vehicles_wrapper(self, user_id: int, presenter: VehiclePresenterInterface):
        try:
            items = self.list_user_vehicles(user_id=user_id)
            return presenter.present_user_vehicles(items)
        except InvalidUserVehicleQuery as e:
            return presenter.present_invalid_input(str(e))

    def list_user_vehicles(self, user_id: int) -> List[UserVehicleDetailDTO]:
        if not isinstance(user_id, int) or user_id <= 0:
            raise InvalidUserVehicleQuery("Query param 'user_id' must be a positive integer.")
        return self.storage.list_user_vehicles(user_id=user_id)