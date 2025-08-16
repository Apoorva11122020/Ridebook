from typing import List, Optional

from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError

from ridebooking.exceptions.custom_exceptions import InvalidVehicleDataException, InvalidVehicleIdException, \
    DuplicateVehicleNumberException
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.models.vehicle import Vehicle
from ridebooking.models.userVehicle import UserVehicle

class VehicleStorageImplementation(VehicleStorageInterface):
    def list_vehicles(self) -> List[VehicleDetailDTO]:
        qs = Vehicle.objects.all().only(
            "vehicle_id", "name", "category", "car_type"
        )
        return [
            VehicleDetailDTO(
                id=v.vehicle_id,
                name=v.name,
                category=v.category,
                car_type=v.car_type or None,
            )
            for v in qs
        ]

    def create_vehicles(self, name:str,category:str,car_type:Optional[str]) ->VehicleDetailDTO:
        obj=Vehicle.objects.create(
            name=name,
            category=category,
            car_type=car_type
        )
        print("obj----------------------",obj.vehicle_id,obj)
        vechile_dto= VehicleDetailDTO(
            id=obj.vehicle_id,
            name=obj.name,
            category=obj.category,
            car_type=obj.car_type or None
        )
        print("vechicle_dto_storage----------------------------",vechile_dto,vechile_dto.id,vechile_dto.name)
        return vechile_dto

    def list_user_vehicles(self,user_id:int) ->List[UserVehicleDetailDTO]:
        qs=(UserVehicle.objects
            .filter(owner_user_id=user_id)
            .select_related("vehicle")
            .only("id","vehicle_number","vehicle__vehicle_id", "vehicle__name",
                    "vehicle__category", "vehicle__car_type"))

        result: List[UserVehicleDetailDTO] = []
        for uv in qs:
            v = uv.vehicle
            vehicle_dto = VehicleDetailDTO(
                id=v.vehicle_id,
                name=v.name,
                category=v.category,
                car_type=v.car_type or None,
            )
            result.append(UserVehicleDetailDTO(
                id=uv.pk,
                vehicle_number=uv.vehicle_number,
                vehicle_details=vehicle_dto
            ))
        return result

    def create_user_vehicle(
            self,
            user_id: int,
            vehicle_id: int,
            vehicle_number: str,
            brand: Optional[str] = None,
            model: Optional[str] = None,
    ) -> UserVehicleDetailDTO:
        try:
            v = Vehicle.objects.only("vehicle_id", "name", "category", "car_type").get(vehicle_id=vehicle_id)
            print(v.vehicle_id, "ggvggv-------------------------------------------------jhvv ")
        except ObjectDoesNotExist:
            raise InvalidVehicleIdException("Invalid vehicle_id")

        try:
            uv = UserVehicle.objects.create(
                owner_user_id=user_id,
                vehicle_id=vehicle_id,
                vehicle_number=vehicle_number,
            )
        except IntegrityError:

            raise DuplicateVehicleNumberException("vehicle_number already exists")


        vd_to = VehicleDetailDTO(
            id=v.vehicle_id,
            name=v.name,
            category=v.category,
            car_type=v.car_type or None,
        )
        print(vd_to, "ggvggv-------------------------------------------------jhvv ")
        return UserVehicleDetailDTO(
            id=uv.pk,
            vehicle_number=uv.vehicle_number,
            vehicle_details=vd_to,
        )






