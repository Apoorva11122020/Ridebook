# ridebooking/storages/ride_search_storage_implementation.py
from datetime import date, datetime, time
from typing import List, Optional
from django.db.models import Q, Count, Subquery, OuterRef, Avg, Value
from django.db.models.functions import Coalesce

from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import RideSearchStorageInterface
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchItemDTO, RiderInfoDTO, VehicleInfoDTO
from ridebooking.models.ride import Ride
from ridebooking.models.userVehicle import UserVehicle   # ← ensure correct module name
from ridebooking.models.review import Review

_ALLOWED_PREFS = {"smoking", "music", "pets", "ac"}

class RideSearchStorageImplementation(RideSearchStorageInterface):
    def search_rides(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
        vehicle_category: Optional[str],
        preferences: list[str],
    ) -> List[RideSearchItemDTO]:

        # Day range instead of __date
        start = datetime.combine(ride_date, time.min)
        end   = datetime.combine(ride_date, time.max)



        qs = (
            Ride.objects
            .select_related("rider_user", "vehicle")
            .filter(
                from_location__iexact=(from_location or "").strip(),
                to_location__iexact=(to_location or "").strip(),
                departure_datetime__gte=start,
                departure_datetime__lte=end,
            )
        )

        # Category (tolerant; skip if empty)
        if vehicle_category:
            qs = qs.filter(vehicle__category__iexact=str(vehicle_category).strip())

        # Preferences:
        # If you didn't create RidePreference rows during ride creation, filtering by prefs will
        # exclude everything. So only apply the filter when requested is non-empty.
        requested = [p for p in preferences or [] if p in _ALLOWED_PREFS]
        if requested:
            # “ANY match” to avoid over-filtering; switch to the ALL-match block if you want strict.
            qs = qs.filter(ridepreference__preference_type__in=requested).distinct()

            # --- If you want ALL requested prefs instead, use this and remove the ANY block above:
            # qs = qs.annotate(
            #     match_prefs=Count(
            #         "ridepreference",
            #         filter=Q(ridepreference__preference_type__in=requested),
            #         distinct=True,
            #     )
            # ).filter(match_prefs=len(requested))

        # Annotate vehicle number and rider rating (optional; doesn’t affect filtering)
        veh_num_sq = (
            UserVehicle.objects
            .filter(owner_user_id=OuterRef("rider_user_id"), vehicle_id=OuterRef("vehicle_id"))
            .values("vehicle_number")[:1]
        )
        rider_rating_sq = (
            Review.objects
            .filter(reviewee_user_id=OuterRef("rider_user_id"))
            .values("reviewee_user_id")
            .annotate(avg=Avg("rating"))
            .values("avg")[:1]
        )
        qs = qs.annotate(
            vehicle_number=Subquery(veh_num_sq),
            rider_rating=Coalesce(Subquery(rider_rating_sq), Value(None)),
        )

        items: List[RideSearchItemDTO] = []
        for r in qs:
            rating_val = getattr(r, "rider_rating", None)
            veh_num_val = getattr(r, "vehicle_number", None)

            rider = RiderInfoDTO(
                name=r.rider_user.name,
                rating=float(rating_val) if rating_val is not None else None,
            )
            vehicle = VehicleInfoDTO(
                category=r.vehicle.category,
                car_type=r.vehicle.car_type,
                vehicle_number=veh_num_val,
            )
            items.append(
                RideSearchItemDTO(
                    ride_id=r.ride_id,
                    from_location=r.from_location,
                    to_location=r.to_location,
                    departure_datetime=r.departure_datetime,
                    price_per_seat=r.price_per_seat,
                    available_seats=r.available_seat,
                    rider=rider,
                    vehicle=vehicle,
                )
            )
        return items
