from datetime import date, datetime, time
from typing import List

from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import RideSearchStorageInterface
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchStorageDTO
from ridebooking.models.ride import Ride

class RideSearchStorageImplementation(RideSearchStorageInterface):
    def fetch_rides_by_route_and_date(
        self,
        from_location: str,
        to_location: str,
        ride_date: date
    ) -> List[RideSearchStorageDTO]:

        qs = (
            Ride.objects
            .select_related("rider_user", "user_vehicle", "user_vehicle__vehicle")
            .filter(
                from_location__iexact=from_location.strip(),
                to_location__iexact=to_location.strip(),
                departure_datetime__gte=datetime.combine(ride_date, time.min),
                departure_datetime__lte=datetime.combine(ride_date, time.max),
            )
        )

        return [
            RideSearchStorageDTO(
                ride_id=ride_obj.ride_id,
                from_location=ride_obj.from_location,
                to_location=ride_obj.to_location,
                departure_datetime=ride_obj.departure_datetime,
                expected_arrival_time=ride_obj.expected_arrival_time,
                price_per_seat=str(ride_obj.price_per_seat),
                available_seats=ride_obj.available_seat,
                special_instructions=getattr(ride_obj, "special_instructions", None),
                rider_user_id=str(ride_obj.rider_user.user_id),
                rider_name=ride_obj.rider_user.name,
                rider_email=ride_obj.rider_user.email,
                rider_created_at=ride_obj.rider_user.created_at,
                user_vehicle_id=ride_obj.user_vehicle.id,
                vehicle_id=ride_obj.user_vehicle.vehicle.vehicle_id,
                vehicle_name=ride_obj.user_vehicle.vehicle.name,
                vehicle_category=ride_obj.user_vehicle.vehicle.category,
                vehicle_car_type=getattr(ride_obj.user_vehicle.vehicle, "car_type", None),
            )
            for ride_obj in qs
        ]
