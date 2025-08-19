from typing import Optional
from typing import Iterable, List, Tuple
from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from uuid import UUID
from ridebooking.exceptions.custom_exceptions import InvalidVehicleIdException, \
    DuplicateVehicleNumberException
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO, UserVehicleMapDTO
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import VehicleStorageInterface
from ridebooking.models.vehicle import Vehicle
from ridebooking.models.userVehicle import UserVehicle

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

    def create_vehicles(
            self, name:str,category:str,car_type:Optional[str]) ->VehicleDetailDTO:
        obj=Vehicle.objects.create(
            name=name,
            category=category,
            car_type=car_type
        )
        vehicle_dto = self._convert_vehicle_obj_to_dto(obj)
        return vehicle_dto

    @staticmethod
    def _convert_vehicle_obj_to_dto(obj: Vehicle):
        vehicle_dto = VehicleDetailDTO(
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
            user_id: str,
            vehicle_id: int,
            vehicle_number: str,
    ) -> UserVehicleMapDTO:
        obj = UserVehicle.objects.create(
            owner_user_id=user_id,
            vehicle_id=vehicle_id,
            vehicle_number=vehicle_number
        )

        return UserVehicleMapDTO(
            user_vehicle_id=obj.pk,
            vehicle_number=obj.vehicle_number,
            owner_user_id=str(obj.owner_user_id),
            vehicle_id=obj.vehicle_id
        )

    def get_user_vehicle_by_id(self, user_vehicle_id: int) -> UserVehicleDetailDTO:
        try:
            uv = UserVehicle.objects.select_related("vehicle").get(id=user_vehicle_id)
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
            id=str(uv.pk),
            vehicle_number=uv.vehicle_number,
            vehicle_details=vehicle_dto,
        )

    def get_user_vehicle_numbers(
        self, owner_user_ids: Iterable[str], vehicle_ids: Iterable[int]
    ) -> List[UserVehicleMapDTO]:
        owners = list({str(o) for o in owner_user_ids})
        veh   = list({int(v) for v in vehicle_ids})
        if not owners or not veh:
            return []

        rows = (
            UserVehicle.objects
            .filter(owner_user_id__in=owners, vehicle_id__in=veh)
            .values("owner_user_id", "vehicle_id", "id", "vehicle_number")
        )
        return [
            UserVehicleMapDTO(
                owner_user_id=str(row["owner_user_id"]),
                vehicle_id=int(row["vehicle_id"]),
                user_vehicle_id=str(row["id"]) if row["id"] is not None else None,
                vehicle_number=row.get("vehicle_number"),
            )
            for row in rows
        ]






