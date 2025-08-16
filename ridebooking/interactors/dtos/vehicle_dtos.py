from typing import Optional
from dataclasses import dataclass
class VehicleDetailDTO:
    def __init__(self, id: int, name: str, category: str, car_type: Optional[str]):
        self.id = id
        self.name = name
        self.category = category
        self.car_type = car_type

class UserVehicleDetailDTO:
    def __init__(self, id: int, vehicle_number: str, vehicle_details: VehicleDetailDTO):
        self.id = id
        self.vehicle_number = vehicle_number
        self.vehicle_details = vehicle_details

@dataclass
class UserVehicleDTO:
    def __init__(self, id: Optional[int], vehicle_number: Optional[str], vehicle_details: VehicleDetailDTO):
        self.id = id
        self.vehicle_number = vehicle_number
        self.vehicle_details = vehicle_details
