# ridebooking/storages/ride_details_storage_implementation.py

from typing import Optional

from ridebooking.models.ride import Ride
from ridebooking.models.userVehicle import UserVehicle          # <-- change to user_vehicle if that's your file name
from ridebooking.models.ridePreference import RidePreference    # <-- change to ride_preference if needed

from ridebooking.interactors.storage_interfaces.ride_detail_storage_interface import RideDetailStorageInterface
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO
from ridebooking.interactors.dtos.ride_dtos import RideDTO, RiderDTO


class RideDetailsStorageImplementation(RideDetailStorageInterface):
    def fetch_ride_detail(self, ride_id: int) -> Optional[RideDTO]:
        ride = (
            Ride.objects.select_related("rider_user", "vehicle")
            .filter(ride_id=ride_id)
            .first()
        )
        if ride is None:
            return None

        prefs_qs = (
            RidePreference.objects
            .filter(ride_id=ride.ride_id)  # use id to be extra safe
            .values_list("preference_type", flat=True)
        )

        # normalize to lowercase and strip whitespace so 'Music', ' AC ' etc. still match
        pref_set = {(p or "").strip().lower() for p in prefs_qs}

        preferences = {
            "smoking": "smoking" in pref_set,
            "music": "music" in pref_set,
            "pets": "pets" in pref_set,
            "ac": "ac" in pref_set,
        }

        # rider
        rider_dto = RiderDTO(
            user_id=ride.rider_user.pk,
            name=getattr(ride.rider_user, "name", None),
            email=getattr(ride.rider_user, "email", None),
            created_at=getattr(ride.rider_user, "created_at", None),
        )

        # vehicle details
        vehicle_details_dto = VehicleDetailDTO(
            id=ride.vehicle.pk,
            name=ride.vehicle.name,
            category=ride.vehicle.category,
            car_type=ride.vehicle.car_type,
        )

        # rider's user-vehicle (optional)
        uv = UserVehicle.objects.filter(
            owner_user=ride.rider_user, vehicle=ride.vehicle
        ).first()
        user_vehicle_dto = UserVehicleDetailDTO(
            id=uv.pk if uv else None,
            vehicle_number=uv.vehicle_number if uv else None,
            vehicle_details=vehicle_details_dto,
        )

        return RideDTO(
            ride_id=ride.ride_id,
            rider=rider_dto,
            from_location=ride.from_location,
            to_location=ride.to_location,
            departure_datetime=ride.departure_datetime,
            expected_arrival_time=ride.expected_arrival_time,
            price_per_seat=ride.price_per_seat,
            available_seats=ride.available_seat,  # model field is singular
            special_instructions=ride.special_instructions,
            vehicle=user_vehicle_dto,
            preferences=preferences,
        )
