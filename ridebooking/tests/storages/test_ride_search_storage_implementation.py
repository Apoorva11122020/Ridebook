# ridebooking/tests/storages/test_ride_search_storage_implementation.py
import pytest
from datetime import timedelta
from decimal import Decimal

from ridebooking.storages.ride_search_storage_implementation import (
    RideSearchStorageImplementation,
)
from ridebooking.tests.factories.models import (
    UserFactory,
    VehicleFactory,
    RideFactory,
    ReviewFactory,
    UserVehicleFactory,
)


@pytest.mark.django_db
class TestRideSearchStorageImplementation:
    @pytest.fixture
    def ride_storage(self):
        return RideSearchStorageImplementation()

    def test_search_rides(self, ride_storage):
        # -------- arrange --------
        rider = UserFactory()
        vehicle = VehicleFactory(category="car", car_type="sedan")
        user_vehicle = UserVehicleFactory(
            owner_user=rider,
            vehicle=vehicle,
            vehicle_number="KA01AB1234",
        )

        ride = RideFactory(
            rider_user=rider,
            user_vehicle=user_vehicle,   # <-- pass a UserVehicle instance
            from_location="Bengaluru",
            to_location="Pune",
            price_per_seat=Decimal("100.45"),
            available_seat=3,
        )

        # two reviews for the rider on this ride (rating aggregation lives outside storage)
        ReviewFactory(ride=ride, reviewer_user=UserFactory(), reviewee_user=rider, rating=5)
        ReviewFactory(ride=ride, reviewer_user=UserFactory(), reviewee_user=rider, rating=4)

        # -------- act --------
        items = ride_storage.fetch_rides_by_route_and_date(
            from_location="bengaluru",                 # case-insensitive match
            to_location="PUNE",
            ride_date=ride.departure_datetime.date(),
        )

        # -------- assert --------
        assert len(items) == 1
        it = items[0]

        # Base fields from the ride (exact types may be model or DTO; compare safely)
        assert getattr(it, "ride_id", None) == ride.ride_id
        assert getattr(it, "from_location", None) == ride.from_location
        assert getattr(it, "to_location", None) == ride.to_location
        assert getattr(it, "departure_datetime", None) == ride.departure_datetime

        # price may be Decimal or str depending on your DTO; normalize via str
        assert str(getattr(it, "price_per_seat", "")) == str(ride.price_per_seat)

        # available_seat vs available_seats — support both
        got_avail = getattr(it, "available_seats", getattr(it, "available_seat", None))
        assert got_avail == ride.available_seat

        # If your storage populates user_vehicle on the returned object/DTO, you can optionally assert:
        # uv = getattr(it, "user_vehicle", None)
        # if uv is not None:
        #     assert getattr(uv, "vehicle_number", None) == "KA01AB1234"

    def test_search_rides_with_multiple_on_same_route_same_date(self, ride_storage):
        # Arrange: two rides on the same route/date; storage should return both
        rider1 = UserFactory()
        rider2 = UserFactory()

        car  = VehicleFactory(category="car",  car_type="sedan")
        auto = VehicleFactory(category="auto", car_type=None)

        uv1 = UserVehicleFactory(owner_user=rider1, vehicle=car,  vehicle_number="TS09AA1111")
        uv2 = UserVehicleFactory(owner_user=rider2, vehicle=auto, vehicle_number="TS09BB2222")

        ride_car = RideFactory(
            rider_user=rider1,
            user_vehicle=uv1,
            from_location="Hyd",
            to_location="Vizag",
            price_per_seat=Decimal("150.00"),
            available_seat=2,
        )
        ride_auto = RideFactory(
            rider_user=rider2,
            user_vehicle=uv2,
            from_location="Hyd",
            to_location="Vizag",
            departure_datetime=ride_car.departure_datetime + timedelta(minutes=30),
            price_per_seat=Decimal("90.00"),
            available_seat=3,
        )

        # Act
        items = ride_storage.fetch_rides_by_route_and_date(
            from_location="Hyd",
            to_location="Vizag",
            ride_date=ride_car.departure_datetime.date(),
        )

        # Assert: storage returns both rides for that route+date (category filtering is interactor-level)
        got_ids = {getattr(x, "ride_id", None) for x in items}
        assert got_ids == {ride_car.ride_id, ride_auto.ride_id}

    def test_search_rides_returns_empty_when_no_match(self, ride_storage):
        # Arrange: one ride exists, but we query with a different date
        rider = UserFactory()
        vehicle = VehicleFactory(category="car", car_type="suv")
        uv = UserVehicleFactory(owner_user=rider, vehicle=vehicle, vehicle_number="TN01CC3333")

        ride = RideFactory(
            rider_user=rider,
            user_vehicle=uv,
            from_location="Chennai",
            to_location="Bengaluru",
            price_per_seat=Decimal("500.00"),
            available_seat=4,
        )
        non_matching_date = ride.departure_datetime.date() + timedelta(days=1)

        # Act
        items = ride_storage.fetch_rides_by_route_and_date(
            from_location="Chennai",
            to_location="Bengaluru",
            ride_date=non_matching_date,  # different date → should not match
        )

        # Assert
        assert items == []
