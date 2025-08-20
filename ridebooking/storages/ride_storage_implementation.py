from decimal import Decimal
from datetime import datetime
from typing import Optional, Dict

from django.db import transaction
from django.db.models import Max
from django.core.exceptions import ObjectDoesNotExist

from ridebooking.interactors.storage_interfaces.ride_storage_interface import RideStorageInterface
from ridebooking.interactors.dtos.ride_dtos import RideDTO, RiderDTO
from ridebooking.interactors.dtos.ride_dtos import UserVehicleDetailDTO
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO
from ridebooking.models.ridePreference import RidePreference

from ridebooking.models.ride import Ride
from ridebooking.models.user import User
from ridebooking.models.userVehicle import UserVehicle

from ridebooking.exceptions.custom_exceptions import InvalidVehicleNumberException, UserDoesNotOwnVehicleException


class RideStorageImplementation(RideStorageInterface):
    @transaction.atomic
    def create_ride(
        self,
        rider_user_id: str,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat: str,
        available_seats: int,
        special_instructions: Optional[str],
        user_vehicle_id: int,
    ) -> RideDTO:

   

        ride = Ride.objects.create(
            ride_id=ride.ride_id,
            rider_user_id=rider_user_id,
            from_location=from_location,
            to_location=to_location,
            departure_datetime=departure_datetime,
            expected_arrival_time=expected_arrival_time,
            price_per_seat=Decimal(price_per_seat),
            available_seat=available_seats,
            special_instructions=special_instructions,
            user_vehicle_id=user_vehicle_id,
        )

        # Hydrate related details to return as DTO
        try:
            user = User.objects.only("user_id", "name", "email", "created_at").get(user_id=rider_user_id)
        except ObjectDoesNotExist:
            # In rare cases if user isn't found, return minimal rider dto
            rider_dto = RiderDTO(user_id=str(rider_user_id), name="", email="", created_at=None)
        else:
            rider_dto = RiderDTO(
                user_id=str(user.user_id),
                name=user.name,
                email=user.email,
                created_at=user.created_at,
            )

        try:
            uv = (
                UserVehicle.objects
                .select_related("vehicle")
                .only(
                    "id",
                    "vehicle_number",
                    "vehicle__vehicle_id",
                    "vehicle__name",
                    "vehicle__category",
                    "vehicle__car_type",
                )
                .get(pk=user_vehicle_id)
            )
            v = uv.vehicle
            vehicle_dto = VehicleDetailDTO(
                id=v.vehicle_id,
                name=v.name,
                category=v.category,
                car_type=v.car_type or None,
            )
            user_vehicle_detail_dto = UserVehicleDetailDTO(
                id=uv.pk,
                vehicle_number=uv.vehicle_number,
                vehicle_details=vehicle_dto,
            )
        except ObjectDoesNotExist:
            # If uv missing, still return with a minimal vehicle dto
            user_vehicle_detail_dto = UserVehicleDetailDTO(
                id=user_vehicle_id,
                vehicle_number=None,
                vehicle_details=VehicleDetailDTO(id=None, name=None, category=None, car_type=None),
            )

        return RideDTO(
            ride_id=ride.ride_id,
            rider=rider_dto,
            from_location=ride.from_location,
            to_location=ride.to_location,
            departure_datetime=ride.departure_datetime,
            expected_arrival_time=ride.expected_arrival_time,
            price_per_seat=str(ride.price_per_seat),
            available_seats=ride.available_seat,
            special_instructions=ride.special_instructions,
            vehicle=user_vehicle_detail_dto,
            preferences={},
        )

    def create_ride_preferences(
        self,
        ride_id: int,
        preferences: Dict[str, bool],
    ) -> None:
        allowed = {"smoking", "music", "pets", "ac"}
        to_create = []
        for key, flag in (preferences or {}).items():
            k = (key or "").strip().lower()
            if flag and k in allowed:
                to_create.append(RidePreference(ride_id=ride_id, preference_type=k))
        if to_create:
            RidePreference.objects.bulk_create(to_create)

