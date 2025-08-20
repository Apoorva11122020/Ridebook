from datetime import date, datetime, time
from typing import List, Optional,Dict

from django.db.models.aggregates import Count

from ridebooking.interactors.dtos.vehicle_dtos import UserVehicleDetailDTO,VehicleDetailDTO
from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import RideSearchStorageInterface
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchStorageDTO
from ridebooking.models.ride import Ride

class RideSearchStorageImplementation(RideSearchStorageInterface):
    def fetch_rides_by_route_and_date(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
    ) -> List[RideSearchStorageDTO]:

        qs = (
            Ride.objects
            .filter(
                from_location__iexact=from_location.strip(),
                to_location__iexact=to_location.strip(),
                departure_datetime__gte=datetime.combine(ride_date, time.min),
                departure_datetime__lte=datetime.combine(ride_date, time.max),
            )
        )
        # qs = qs.annotate(
        #     blocked_count=Count(
        #         "booking",
        #         filter=Q(
        #             booking__passenger_user_id=exclude_user_id,
        #             booking__status__in=["cancelled", "declined"],
        #         ),
        #         distinct=True,
        #     )
        # ).filter(blocked_count=0)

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
            )
            for ride_obj in qs
        ]

    def filter_ride_ids_by_vehicle_category(self, ride_ids: List[int], category: str | None) -> List[int]:
        if not ride_ids or not category:
            return ride_ids or []
        qs = (
            Ride.objects
            .filter(ride_id__in=ride_ids, user_vehicle__vehicle__category__iexact=str(category).strip())
            .values_list("ride_id", flat=True)
        )
        return list(qs)


    def get_user_vehicles_for_rides(self, ride_ids: List[int]) -> dict[int, UserVehicleDetailDTO]:
        if not ride_ids:
            return {}

        qs = (
            Ride.objects
            .filter(ride_id__in=ride_ids)
            .select_related("user_vehicle", "user_vehicle__vehicle")
        )

        result: dict[int, UserVehicleDetailDTO] = {}
        for ride in qs:
            uv = ride.user_vehicle
            if uv is None:
                continue
            v = uv.vehicle
            vehicle_dto = VehicleDetailDTO(
                id=v.vehicle_id,
                name=v.name,
                category=v.category,
                car_type=v.car_type or None,
            )
            result[int(ride.ride_id)] = UserVehicleDetailDTO(
                id=uv.pk,
                vehicle_number=uv.vehicle_number,
                vehicle_details=vehicle_dto,
            )
        return result

    def get_owner_user_ids_for_rides(self, ride_ids: List[int]) -> Dict[int, str]:
        if not ride_ids:
            return {}
        rows = (
            Ride.objects
            .filter(ride_id__in=ride_ids)
            .values("ride_id", "user_vehicle__owner_user_id")
        )
        return {int(r["ride_id"]): str(r["user_vehicle__owner_user_id"]) for r in rows}