from typing import List
from django.http import HttpResponse

from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface

class GetListVehicleInteractor:
    def __init__(self,vehicle_storage:VehicleStorageInterface):
        self.vehicle_storage=vehicle_storage

    def get_list_vehicles_wrapper(self,presenter:VehiclePresenterInterface):
        vehicles=self.list_vehicles()
        return presenter.present_vehicles(vehicles)

    def list_vehicles(self)->List[VehicleDetailDTO]:
        return self.vehicle_storage.list_vehicles()