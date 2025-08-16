from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from ridebooking.interactors.presenter_interfaces.ride_detail_presenter_interface import RideDetailPresenterInterface
from ridebooking.interactors.dtos.ride_dtos import RideDTO

def _iso(dt):
    if dt is None:
        return None
    if isinstance(dt, datetime):
        s = dt.isoformat()
        return s.replace("+00:00", "Z")
    return str(dt)

class RideDetailPresenter(RideDetailPresenterInterface):
    def present_ride(self, ride: RideDTO):
        payload = {
            "ride_id": ride.ride_id,
            "rider": {
                "user_id": ride.rider.user_id,
                "name": ride.rider.name,
                "email": ride.rider.email,
                "created_at": _iso(ride.rider.created_at),
            },
            "from_location": ride.from_location,
            "to_location": ride.to_location,
            "departure_datetime": _iso(ride.departure_datetime),
            "expected_arrival_time": _iso(ride.expected_arrival_time),
            "price_per_seat": float(ride.price_per_seat),
            "available_seats": int(ride.available_seats),
            "special_instructions": ride.special_instructions,
            "vehicle": {
                "id": ride.vehicle.id if ride.vehicle.id is not None else 0,
                "vehicle_number": ride.vehicle.vehicle_number or "",
                "vehicle_details": {
                    "id": ride.vehicle.vehicle_details.id,
                    "name": ride.vehicle.vehicle_details.name,
                    "category": ride.vehicle.vehicle_details.category,
                    "car_type": ride.vehicle.vehicle_details.car_type or "",
                },
            },
            "preferences": {
                "smoking": bool(ride.preferences.get("smoking", False)),
                "music": bool(ride.preferences.get("music", False)),
                "pets": bool(ride.preferences.get("pets", False)),
                "ac": bool(ride.preferences.get("ac", False)),
            },
        }
        return Response(payload, status=status.HTTP_200_OK)

    def present_not_found(self):
        return Response(
            {"success": False, "error": {"code": 404, "message": "Ride not found", "details": None}},
            status=status.HTTP_404_NOT_FOUND,
        )

    def present_invalid_ride_id(self):
        return Response(
            {"success": False, "error": {"code": 400, "message": "Path param 'ride_id' must be a positive integer.", "details": None}},
            status=status.HTTP_400_BAD_REQUEST,
        )
