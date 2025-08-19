from __future__ import annotations

from datetime import date
from typing import Dict, List, Optional, Tuple

from django.http import HttpResponse

from ridebooking.constants.enum import SearchVehicleCategory
from ridebooking.constants.exception_messages import (
    SEARCH_RIDE_DATE_REQUIRED_MESSAGE, SEARCH_RIDE_LOCATIONS_REQUIRED_MESSAGE
)
from ridebooking.exceptions.custom_exceptions import InvalidRideSearchException
from ridebooking.interactors.dtos.ride_dtos import RideDTO, RiderDTO
from ridebooking.interactors.dtos.ride_search_dtos import (
    RiderInfoDTO,
    VehicleInfoDTO,
    RideSearchItemDTO,
    RideSearchStorageDTO,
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

Pair = Tuple[str, int]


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
		if not ride_storage_dtos:
			return []

		rides = [self._build_ride_dto(ride_storage_dto) for ride_storage_dto in ride_storage_dtos]

		if vehicle_category:
			rides = self._filter_by_category(rides, vehicle_category)
			if not rides:
				return []

		if preferences:
			wanted_ids = set(
				self.pref_storage.find_ride_ids_with_all_prefs(
					[r.ride_id for r in rides], preferences
				)
			)
			if not wanted_ids:
				return []
			rides = [r for r in rides if r.ride_id in wanted_ids]

		uv_numbers = self.user_vehicle_storage.get_user_vehicle_numbers(
			owner_user_ids=(r.rider.user_id for r in rides),
			vehicle_ids=(r.vehicle.vehicle_details.id for r in rides),
		)
		uv_numbers_dict = {(u.owner_user_id, u.vehicle_id): u.vehicle_number for u in uv_numbers}

		rider_ids = list({str(r.rider.user_id) for r in rides})
		avg_rating_map = self.review_storage.get_average_ratings_for_users(rider_ids)

		return [self._make_item(r, uv_numbers_dict, avg_rating_map) for r in rides]

	def _build_ride_dto(self, ride_storage_dto: RideSearchStorageDTO) -> RideDTO:
		rider = RiderDTO(
			user_id=ride_storage_dto.rider_user_id,
			name=ride_storage_dto.rider_name,
			email=ride_storage_dto.rider_email,
			created_at=ride_storage_dto.rider_created_at,
		)

		vehicle = self.user_vehicle_storage.get_user_vehicle_by_id(
			user_vehicle_id=int(ride_storage_dto.user_vehicle_id)
		)

		return RideDTO(
			ride_id=ride_storage_dto.ride_id,
			from_location=ride_storage_dto.from_location,
			to_location=ride_storage_dto.to_location,
			departure_datetime=ride_storage_dto.departure_datetime,
			expected_arrival_time=ride_storage_dto.expected_arrival_time,
			price_per_seat=ride_storage_dto.price_per_seat,
			available_seats=ride_storage_dto.available_seats,
			special_instructions=ride_storage_dto.special_instructions,
			rider=rider,
			vehicle=vehicle,
			preferences={}
		)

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

	@staticmethod
	def _norm(s: Optional[str]) -> str:
		return (s or "").strip().casefold()

	@staticmethod
	def _vehicle_category_norm(r: RideDTO) -> str:
		v = getattr(r, "vehicle", None)
		d = getattr(v, "vehicle_details", None) if v else None
		return SearchRidesInteractor._norm(getattr(d, "category", None))

	def _filter_by_category(self, rides: List[RideDTO], category: str) -> List[RideDTO]:
		cat = self._norm(category)
		if not cat:
			return rides
		return [r for r in rides if self._vehicle_category_norm(r) == cat]

	@staticmethod
	def _make_item(
		r: RideDTO,
		uv_numbers: Dict[Pair, Optional[str]],
		avg_rating_map: Dict[str, float],
	) -> RideSearchItemDTO:

		vd = r.vehicle.vehicle_details
		v_num = uv_numbers.get((str(r.rider.user_id), vd.id))

		rider = RiderInfoDTO(
			name=r.rider.name,
			rating=avg_rating_map.get(str(r.rider.user_id)),
		)
		vehicle = VehicleInfoDTO(
			category=vd.category,
			car_type=vd.car_type,
			vehicle_number=v_num,
		)

		return RideSearchItemDTO(
			ride_id=r.ride_id,
			from_location=r.from_location,
			to_location=r.to_location,
			departure_datetime=r.departure_datetime,
			price_per_seat=r.price_per_seat,
			available_seats=r.available_seats,
			rider=rider,
			vehicle=vehicle,
		)
