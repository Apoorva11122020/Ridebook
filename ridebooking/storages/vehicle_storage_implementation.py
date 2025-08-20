from typing import Optional
from typing import Iterable, List, Tuple, Dict
from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from uuid import UUID
from ridebooking.exceptions.custom_exceptions import InvalidVehicleIdException, \
    DuplicateVehicleNumberException
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO, UserVehicleMapDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.models.vehicle import Vehicle
from ridebooking.models.userVehicle import UserVehicle
from ridebooking.models.ride import Ride

class VehicleStorageImplementation(VehicleStorageInterface):
    def list_vehicles(self) -> List[VehicleDetailDTO]:
        qs = Vehicle.objects.all()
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
        vehicle_dto= VehicleDetailDTO(
            id=obj.vehicle_id,
            name=obj.name,
            category=obj.category,
            car_type=obj.car_type or None
        )
        return vehicle_dto

    def list_user_vehicles(self,user_id:str) ->List[UserVehicleDetailDTO]:
        if not user_id:
            raise ValueError("Missing user_id for list_user_vehicles")

        try:
            user_uuid = user_id if isinstance(user_id, UUID) else UUID(str(user_id))
        except Exception as e:
            raise ValueError(f"Invalid user_id '{user_id}'") from e
        qs=(UserVehicle.objects
            .filter(owner_user_id=user_uuid)
            .select_related("vehicle")
            )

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
            user_id: str,
            vehicle_id: int,
            vehicle_number: str,
            brand: Optional[str] = None,
            model: Optional[str] = None,
    ) -> UserVehicleMapDTO:
        try:
            v = Vehicle.objects.only("vehicle_id", "name", "category", "car_type").get(vehicle_id=vehicle_id)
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


        return UserVehicleMapDTO(
            owner_user_id=str(uv.owner_user.pk),
            vehicle_id=v.vehicle_id,
            user_vehicle_id=str(uv.pk),
            vehicle_number=uv.vehicle_number,
        )



    def get_user_vehicle_by_id(self, user_vehicle_id: int) -> UserVehicleDetailDTO:
        try:
            uv = (
                UserVehicle.objects
                .select_related("vehicle")
                .get(pk=user_vehicle_id)
            )
        except ObjectDoesNotExist:
            raise InvalidVehicleIdException("Invalid user_vehicle_id")

        v = uv.vehicle
        vehicle_dto = VehicleDetailDTO(
            id=v.vehicle_id,
            name=v.name,
            category=v.category,
            car_type=v.car_type or None,
        )
        return UserVehicleDetailDTO(
            id=uv.pk,
            vehicle_number=uv.vehicle_number,
            vehicle_details=vehicle_dto,
        )








