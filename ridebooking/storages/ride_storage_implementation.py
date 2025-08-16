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
from ridebooking.models.vehicle import Vehicle
from ridebooking.models.userVehicle import UserVehicle

from ridebooking.exceptions.custom_exceptions import (
    UserDoesNotOwnVehicleException,
    InvalidVehicleNumberException,
)


class RideStorageImplementation(RideStorageInterface):
    @transaction.atomic
    def create_ride(
        self,
        rider_user_id: int,
        from_location: str,
        to_location: str,
        departure_datetime: datetime,
        expected_arrival_time: datetime,
        price_per_seat: str,
        available_seats: int,
        special_instructions: Optional[str],
        vehicle_number: str,
        preferences: Dict[str, bool],
    ) -> RideDTO:

        try:
            uv = (UserVehicle.objects
                  .select_related("vehicle", "owner_user")
                  .get(owner_user_id=rider_user_id, vehicle_number=vehicle_number))
        except ObjectDoesNotExist:
            if UserVehicle.objects.filter(vehicle_number=vehicle_number).exists():
                raise UserDoesNotOwnVehicleException("User doesn't own the specified vehicle")
            raise InvalidVehicleNumberException("Invalid vehicle_number")

        v: Vehicle = uv.vehicle

        next_id = (Ride.objects.aggregate(x=Max("ride_id"))["x"] or 0) + 1

        obj = Ride.objects.create(
            ride_id=next_id,
            rider_user_id=rider_user_id,
            from_location=from_location,
            to_location=to_location,
            departure_datetime=departure_datetime,
            expected_arrival_time=expected_arrival_time,
            price_per_seat=Decimal(price_per_seat),
            available_seat=available_seats,
            special_instructions=special_instructions,
            vehicle_id=v.vehicle_id,
        )


        u: User = uv.owner_user
        rider_dto = RiderDTO(
            user_id=u.user_id,
            name=u.name,
            email=u.email,
            created_at=u.created_at,
        )

        # Vehicle nested
        vehicle_detail = VehicleDetailDTO(
            id=v.vehicle_id,
            name=v.name,
            category=v.category,
            car_type=v.car_type or None,
        )
        user_vehicle_detail = UserVehicleDetailDTO(
            id=uv.pk,
            vehicle_number=uv.vehicle_number,
            vehicle_details=vehicle_detail
        )

        ride_dto = RideDTO(
            ride_id=obj.ride_id,
            rider=rider_dto,
            from_location=obj.from_location,
            to_location=obj.to_location,
            departure_datetime=obj.departure_datetime,
            expected_arrival_time=obj.expected_arrival_time,
            price_per_seat=str(obj.price_per_seat),
            available_seats=obj.available_seat,
            special_instructions=obj.special_instructions,
            vehicle=user_vehicle_detail,
            preferences=preferences,
        )
        allowed = {"smoking", "music", "pets", "ac"}
        to_create = []
        for key, flag in (preferences or {}).items():  # preferences: Dict[str, bool]
            k = (key or "").strip().lower()
            if flag and k in allowed:
                to_create.append(RidePreference(ride=obj, preference_type=k))
        if to_create:
            RidePreference.objects.bulk_create(to_create)
        return ride_dto

