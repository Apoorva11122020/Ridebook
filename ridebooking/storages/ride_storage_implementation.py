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
            user_vehicle_id=user_vehicle_id,
        )

        return obj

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

