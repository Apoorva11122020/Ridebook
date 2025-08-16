from django.http import JsonResponse, HttpResponse
from ridebooking.interactors.dtos.ride_dtos import RideDTO
from ridebooking.interactors.presenter_interfaces.ride_presenter_interface import RidePresenterInterface

class RidePresenter(RidePresenterInterface):
    def present_ride_created(self, ride: RideDTO) -> HttpResponse:
        r = ride
        body = {
            "ride_id": r.ride_id,
            "rider": {
                "user_id": r.rider.user_id,
                "name": r.rider.name,
                "email": r.rider.email,
                "created_at": r.rider.created_at.isoformat(),
            },
            "from_location": r.from_location,
            "to_location": r.to_location,
            "departure_datetime": r.departure_datetime.isoformat(),
            "expected_arrival_time": r.expected_arrival_time.isoformat(),
            "price_per_seat": r.price_per_seat,
            "available_seats": r.available_seats,
            "special_instructions": r.special_instructions,
            "vehicle": {
                "id": r.vehicle.id,
                "vehicle_number": r.vehicle.vehicle_number,
                "vehicle_details": {
                    "id": r.vehicle.vehicle_details.id,
                    "name": r.vehicle.vehicle_details.name,
                    "category": r.vehicle.vehicle_details.category,
                    "car_type": r.vehicle.vehicle_details.car_type,
                }
            },
            "preferences": r.preferences,  # {"smoking": bool, ...}
        }
        return JsonResponse(body, status=201)

    def present_invalid_input(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 400, "message": message, "details": None}},
            status=400,
        )

    def present_forbidden(self, message: str) -> HttpResponse:
        return JsonResponse(
            {"success": False, "error": {"code": 403, "message": message, "details": None}},
            status=403,
        )
