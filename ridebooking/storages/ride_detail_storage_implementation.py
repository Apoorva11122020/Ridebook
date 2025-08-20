# ridebooking/storages/ride_details_storage_implementation.py

from typing import Optional

from ridebooking.models.ride import Ride

from ridebooking.interactors.storage_interfaces.ride_detail_storage_interface import RideDetailStorageInterface
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO
from ridebooking.interactors.dtos.ride_dtos import RideDTO, RiderDTO


class RideDetailsStorageImplementation(RideDetailStorageInterface):
	def fetch_ride_detail(self, ride_id: int) -> Optional[RideDTO]:
		ride = (
			Ride.objects.select_related("rider_user", "user_vehicle", "user_vehicle__vehicle")
			.filter(ride_id=ride_id)
			.first()
		)
		if ride is None:
			return None

		# rider
		rider_dto = RiderDTO(
			user_id=str(ride.rider_user.pk),
			name=getattr(ride.rider_user, "name", None),
			email=getattr(ride.rider_user, "email", None),
			created_at=getattr(ride.rider_user, "created_at", None),
		)

		# vehicle details via ride.user_vehicle.vehicle
		v = getattr(ride.user_vehicle, "vehicle", None)
		vehicle_details_dto = VehicleDetailDTO(
			id=v.pk if v else None,
			name=getattr(v, "name", None),
			category=getattr(v, "category", None),
			car_type=getattr(v, "car_type", None),
		)

		user_vehicle = getattr(ride, "user_vehicle", None)
		user_vehicle_dto = UserVehicleDetailDTO(
			id=user_vehicle.pk if user_vehicle else None,
			vehicle_number=getattr(user_vehicle, "vehicle_number", None) if user_vehicle else None,
			vehicle_details=vehicle_details_dto,
		)

		return RideDTO(
			ride_id=ride.ride_id,
			rider=rider_dto,
			from_location=ride.from_location,
			to_location=ride.to_location,
			departure_datetime=ride.departure_datetime,
			expected_arrival_time=ride.expected_arrival_time,
			price_per_seat=str(ride.price_per_seat),
			available_seats=ride.available_seat,
			special_instructions=ride.special_instructions,
			vehicle=user_vehicle_dto,
			preferences={},
		)
