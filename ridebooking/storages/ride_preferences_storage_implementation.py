
from typing import  List
from django.db.models import Count

from ridebooking.models.ridePreference import RidePreference
from ridebooking.interactors.storage_interfaces.ride_preferences_storage_interface import (
    RidePreferencesStorageInterface,
)

class RidePreferencesStorageImplementation(RidePreferencesStorageInterface):

    def find_ride_ids_with_all_prefs(self, ride_ids: List[int], preferences: List[str]) -> List[int]:
        if not ride_ids or not preferences:
            return ride_ids or []

        # Preferences are stored in lowercase by create_ride_preferences → no need for Lower()
        requested = [p.strip().lower() for p in preferences if p and p.strip()]
        if not requested:
            return ride_ids

        qs = (
            RidePreference.objects
            .filter(ride_id__in=ride_ids, preference_type__in=requested)
            .values("ride_id")
            .annotate(n=Count("preference_type", distinct=True))
            .filter(n=len(requested))
            .values_list("ride_id", flat=True)
        )
        return list(qs)
