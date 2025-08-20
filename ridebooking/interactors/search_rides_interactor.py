from __future__ import annotations

from datetime import date
from typing import List, Optional

from django.http import HttpResponse

from ridebooking.constants.enum import SearchVehicleCategory
from ridebooking.constants.exception_messages import (
	SEARCH_RIDE_DATE_REQUIRED_MESSAGE, SEARCH_RIDE_LOCATIONS_REQUIRED_MESSAGE
)
from ridebooking.exceptions.custom_exceptions import InvalidRideSearchException
# No need for RideDTO here; we construct final items directly
from ridebooking.interactors.dtos.ride_search_dtos import (
	RiderInfoDTO,
	VehicleInfoDTO,
	RideSearchItemDTO,
)
from ridebooking.interactors.presenter_interfaces.ride_search_presenter_interface import (
	RideSearchPresenterInterface,
)
from ridebooking.interactors.storage_interfaces.review_storage_interface import \
	ReviewStorageInterface
from ridebooking.interactors.storage_interfaces.ride_preferences_storage_interface import \
	RidePreferencesStorageInterface
from ridebooking.interactors.storage_interfaces.ride_search_storage_interface import \
	RideSearchStorageInterface
from ridebooking.interactors.storage_interfaces.vehicle_storage_interface import \
	VehicleStorageInterface


class SearchRidesInteractor:
	def __init__(
		self,
		ride_storage: RideSearchStorageInterface,
		pref_storage: RidePreferencesStorageInterface,
		user_vehicle_storage: VehicleStorageInterface,
		review_storage: ReviewStorageInterface,

	):
		self.ride_storage = ride_storage
		self.pref_storage = pref_storage
		self.user_vehicle_storage = user_vehicle_storage
		self.review_storage = review_storage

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
			items = self.search_rides(
				from_location, to_location, ride_date, vehicle_category, preferences
			)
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

		self._validate_request_body(ride_date, from_location, to_location, vehicle_category)

		ride_storage_dtos = self.ride_storage.fetch_rides_by_route_and_date(
			from_location=from_location.strip(),
			to_location=to_location.strip(),
			ride_date=ride_date,
		)


		# Filter ride ids via ride storage (category) and preferences storage
		ride_ids = [s.ride_id for s in ride_storage_dtos]
		ride_ids = self.ride_storage.filter_ride_ids_by_vehicle_category(
			ride_ids=ride_ids, category=vehicle_category
		)
		ride_ids = self.pref_storage.find_ride_ids_with_all_prefs(
			ride_ids=ride_ids, preferences=preferences
		)

		# If nothing left after filtering
		allowed_ids = set(ride_ids)
		if not allowed_ids:
			return []

		# Batch fetch user vehicle details and owner user ids for remaining rides
		vehicles_by_ride = self.ride_storage.get_user_vehicles_for_rides(list(allowed_ids))
		owners_by_ride = self.ride_storage.get_owner_user_ids_for_rides(list(allowed_ids))

		# Ratings per owner user id
		unique_owner_ids = list({uid for uid in owners_by_ride.values() if uid})
		avg_rating_map = self.review_storage.get_average_ratings_for_users(unique_owner_ids)

		# Build final items directly
		items: List[RideSearchItemDTO] = []
		for s in ride_storage_dtos:
			if s.ride_id not in allowed_ids:
				continue
			uv = vehicles_by_ride.get(s.ride_id)
			if uv is None:
				continue
			v = uv.vehicle_details
			vehicle = VehicleInfoDTO(category=v.category, car_type=v.car_type, vehicle_number=uv.vehicle_number)
			owner_id = owners_by_ride.get(s.ride_id)
			rider = RiderInfoDTO(name="", rating=avg_rating_map.get(str(owner_id)))

			items.append(
				RideSearchItemDTO(
					ride_id=s.ride_id,
					from_location=s.from_location,
					to_location=s.to_location,
					departure_datetime=s.departure_datetime,
					price_per_seat=s.price_per_seat,
					available_seats=s.available_seats,
					rider=rider,
					vehicle=vehicle,
				)
			)

		return items

	def _validate_request_body(
		self, ride_date: Optional[date], from_location: Optional[str], 
		to_location: Optional[str], vehicle_category: Optional[str]
	) -> None:
		self._validate_date(ride_date)
		self._validate_locations(from_location, to_location)
		self._validate_vehicle_category(vehicle_category)

	@staticmethod
	def _validate_date(ride_date: Optional[date]) -> None:
		if not ride_date:
			raise InvalidRideSearchException(SEARCH_RIDE_DATE_REQUIRED_MESSAGE)

	@staticmethod
	def _validate_locations(from_location: Optional[str], to_location: Optional[str]) -> None:
		if not from_location or not to_location:
			raise InvalidRideSearchException(SEARCH_RIDE_LOCATIONS_REQUIRED_MESSAGE)

	@staticmethod
	def _validate_vehicle_category(vehicle_category: Optional[str]) -> None:
		if vehicle_category:
			allowed_categories = {category.value for category in SearchVehicleCategory}
			if vehicle_category not in allowed_categories:
				raise InvalidRideSearchException(f"Invalid vehicle_category. Must be one of: {', '.join(allowed_categories)}")

	# Helper removed; assembly is done inline for readability

