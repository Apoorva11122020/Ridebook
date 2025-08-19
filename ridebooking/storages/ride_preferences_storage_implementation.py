
from typing import  List
from django.db.models.functions import Lower

from django.db.models.aggregates import Count

from ridebooking.models.ridePreference import RidePreference
from ridebooking.interactors.storage_interfaces.ride_preferences_storage_interface import (
    RidePreferencesStorageInterface,
)

class RidePreferencesStorageImplementation(RidePreferencesStorageInterface):

    def find_ride_ids_with_all_prefs(self, ride_ids: List[int], preferences: List[str]) -> List[int]:
        if not ride_ids or not preferences:
            return ride_ids or []

        requested = [p.strip().casefold() for p in preferences if p and p.strip()]
        if not requested:
            return ride_ids

        qs = (
            RidePreference.objects
            .filter(ride_id__in=ride_ids)
            .annotate(pref=Lower("preference_type"))
            .filter(pref__in=requested)
            .values("ride_id")
            .annotate(n=Count("pref", distinct=True))
            .filter(n=len(requested))
            .values_list("ride_id", flat=True)
        )
        return list(qs)
