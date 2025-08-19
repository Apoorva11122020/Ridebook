from typing import List
from ridebooking.interactors.dtos.ride_search_dtos import RidePreferencesDTO

class RidePreferencesStorageInterface:
    # def get_preferences_for_rides(self, ride_ids: List[int]) -> List[RidePreferencesDTO]:
    #     pass

    def find_ride_ids_with_all_prefs(self, ride_ids: List[int], preferences: List[str]) -> List[int]:
        pass