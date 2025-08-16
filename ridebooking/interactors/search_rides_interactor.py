from datetime import date
from typing import List, Optional
from django.http import HttpResponse

from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import RideSearchStorageInterface
from ridebooking.interactors.presenter_interfaces.ride_search_presenter_interface import RideSearchPresenterInterface
from ridebooking.interactors.dtos.ride_search_dtos import RideSearchItemDTO
from ridebooking.exceptions.custom_exceptions import InvalidRideSearchException

_ALLOWED_CATEGORIES = {"car", "auto", "bike"}

class SearchRidesInteractor:
    def __init__(self, storage: RideSearchStorageInterface):
        self.storage = storage

    def search_rides_wrapper(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
        vehicle_category: Optional[str],
        preferences: List[str],
        presenter: RideSearchPresenterInterface,
    ) -> HttpResponse:
        try:
            items = self.search_rides(from_location, to_location, ride_date, vehicle_category, preferences)
            return presenter.present_results(items)
        except InvalidRideSearchException as e:
            return presenter.present_invalid_input(str(e))

    def search_rides(
        self,
        from_location: str,
        to_location: str,
        ride_date: date,
        vehicle_category: Optional[str],
        preferences: List[str],
    ) -> List[RideSearchItemDTO]:
        if ride_date is None:  # ← reachable & correct
            raise InvalidRideSearchException("'date' must be a valid date (YYYY-MM-DD).")
        if not from_location or not to_location:
            raise InvalidRideSearchException("'from_location' and 'to_location' are required.")
        if vehicle_category and vehicle_category not in _ALLOWED_CATEGORIES:
            raise InvalidRideSearchException("'vehicle_category' must be one of: car, auto, bike.")

        return self.storage.search_rides(
            from_location=from_location.strip(),
            to_location=to_location.strip(),
            ride_date=ride_date,
            vehicle_category=vehicle_category,
            preferences=preferences or [],
        )
