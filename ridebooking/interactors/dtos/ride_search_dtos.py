class RiderInfoDTO:
    def __init__(self, name: str, rating: float | None):
        self.name = name
        self.rating = rating


class VehicleInfoDTO:
    def __init__(self, category: str, car_type: str | None, vehicle_number: str | None):
        self.category = category
        self.car_type = car_type
        self.vehicle_number = vehicle_number

class RideSearchItemDTO:
    def __init__(
        self,
        ride_id: int,
        from_location: str,
        to_location: str,
        departure_datetime,
        price_per_seat,
        available_seats: int,
        rider: RiderInfoDTO,
        vehicle: VehicleInfoDTO,
    ):
        self.ride_id = ride_id
        self.from_location = from_location
        self.to_location = to_location
        self.departure_datetime = departure_datetime
        self.price_per_seat = price_per_seat
        self.available_seats = available_seats
        self.rider = rider
        self.vehicle = vehicle