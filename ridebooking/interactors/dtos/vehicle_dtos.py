from typing import Optional
from dataclasses import dataclass

@dataclass
class VehicleDetailDTO:
    id: int
    name: str
    category: str
    car_type: Optional[str]

@dataclass
class UserVehicleDetailDTO:
    id: str
    vehicle_number: str
    vehicle_details: VehicleDetailDTO

@dataclass
class UserVehicleDTO:
    id: str
    vehicle_number: str
    vehicle_details: VehicleDetailDTO

@dataclass
class UserVehicleMapDTO:
    owner_user_id: str
    vehicle_id: int
    user_vehicle_id: Optional[str]
    vehicle_number: Optional[str]


# class VehicleDetailDTO:
#     def __init__(self, id: int, name: str, category: str, car_type: Optional[str]):
#         self.id = id
#         self.name = name
#         self.category = category
#         self.car_type = car_type

# class UserVehicleDetailDTO:
#     def __init__(self, id: str, vehicle_number: str, vehicle_details: VehicleDetailDTO):
#         self.id = id
#         self.vehicle_number = vehicle_number
#         self.vehicle_details = vehicle_details

# @dataclass
# class UserVehicleDTO:
#     def __init__(self, id: str, vehicle_number: str, vehicle_details: VehicleDetailDTO):
#         self.id = id
#         self.vehicle_number = vehicle_number
#         self.vehicle_details = vehicle_details
