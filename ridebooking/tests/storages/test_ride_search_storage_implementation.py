import pytest
from datetime import  timedelta
from decimal import Decimal


from ridebooking.storages.ride_search_storage_implementation import (
    RideSearchStorageImplementation,
)
from ridebooking.tests.factories.storage_dtos import RiderInfoDTOFactory,RideSearchItemDTOFactory,VehicleInfoDTOFactory
from ridebooking.tests.factories.models import UserFactory, VehicleFactory, RideFactory, ReviewFactory, \
    UserVehicleFactory


@pytest.mark.django_db
class TestRideSearchStorageImplementation:
    @pytest.fixture
    def ride_storage(self):
        return RideSearchStorageImplementation()

    def test_search_rides(self, ride_storage):
        # -------- arrange --------
        rider = UserFactory()
        vehicle = VehicleFactory(category="car", car_type="sedan")

        ride = RideFactory(
            rider_user=rider,
            vehicle=vehicle,
            from_location="Bengaluru",
            to_location="Pune",
            price_per_seat=Decimal("100.45"),
            available_seat=3,
        )

        # vehicle number for (rider, vehicle)
        UserVehicleFactory(
            owner_user=rider,
            vehicle=vehicle,
            vehicle_number="KA01AB1234",
        )

        ReviewFactory(ride=ride, reviewer_user=UserFactory(), reviewee_user=rider, rating=5)
        ReviewFactory(ride=ride, reviewer_user=UserFactory(), reviewee_user=rider, rating=4)

        expected = RideSearchItemDTOFactory(
            ride_id=ride.ride_id,
            from_location=ride.from_location,
            to_location=ride.to_location,
            departure_datetime=ride.departure_datetime,
            price_per_seat=str(ride.price_per_seat),
            available_seats=ride.available_seat,
            rider=RiderInfoDTOFactory(name=rider.name, rating=4.5),
            vehicle=VehicleInfoDTOFactory(
                category=vehicle.category, car_type=vehicle.car_type, vehicle_number="KA01AB1234"
            ),
        )

        # -------- act --------
        items = ride_storage.search_rides(
            from_location="bengaluru",
            to_location="PUNE",
            ride_date=ride.departure_datetime.date(),
            vehicle_category=None,
            preferences=[],
        )

        # -------- assert --------
        assert len(items) == 1
        it = items[0]

        assert it.ride_id == expected.ride_id
        assert it.from_location == expected.from_location
        assert it.to_location == expected.to_location
        assert it.departure_datetime == expected.departure_datetime
        assert str(it.price_per_seat) == expected.price_per_seat
        assert it.available_seats == expected.available_seats

        assert it.rider.name == expected.rider.name
        import pytest as _pytest
        assert it.rider.rating == _pytest.approx(expected.rider.rating)

        assert it.vehicle.category == expected.vehicle.category
        assert it.vehicle.car_type == expected.vehicle.car_type
        assert it.vehicle.vehicle_number == expected.vehicle.vehicle_number

    def test_search_rides_with_vehicle_category(self, ride_storage):
        #here two rides with same route with some difference in time are created, filtering with vehicle category = auto, assertion is only auto ride is returned

        # ---------- arrange ----------
        rider1 = UserFactory()
        rider2 = UserFactory()

        car = VehicleFactory(category="car", car_type="sedan")
        auto = VehicleFactory(category="auto", car_type=None)

        ride_car = RideFactory(
            rider_user=rider1,
            vehicle=car,
            from_location="Hyd",
            to_location="Vizag",
            price_per_seat=Decimal("150.00"),
            available_seat=2,
        )

        # Ensuring the auto ride is on the same date
        ride_auto = RideFactory(
            rider_user=rider2,
            vehicle=auto,
            from_location="Hyd",
            to_location="Vizag",
            departure_datetime=ride_car.departure_datetime + timedelta(minutes=30),
            price_per_seat=Decimal("90.00"),
            available_seat=3,
        )

        UserVehicleFactory(owner_user=rider1, vehicle=car, vehicle_number="TS09AA1111")
        UserVehicleFactory(owner_user=rider2, vehicle=auto, vehicle_number="TS09BB2222")

        # ---------- act ----------
        items = ride_storage.search_rides(
            from_location="Hyd",
            to_location="Vizag",
            ride_date=ride_car.departure_datetime.date(),  # derive from factory-produced value
            vehicle_category="auto",
            preferences=[],
        )

        # ---------- assert ----------
        assert len(items) == 1
        it = items[0]
        assert it.ride_id == ride_auto.ride_id
        assert it.vehicle.category == "auto"
        assert it.vehicle.vehicle_number == "TS09BB2222"

    def test_search_rides_returns_empty_when_no_match(self, ride_storage):
        #here ride exists but for different date, here im searching with non-matching date so it should return empty list

        # ---------- arrange ----------
        rider = UserFactory()
        vehicle = VehicleFactory(category="car", car_type="suv")

        ride = RideFactory(
            rider_user=rider,
            vehicle=vehicle,
            from_location="Chennai",
            to_location="Bengaluru",
            price_per_seat=Decimal("500.00"),
            available_seat=4,
        )
        non_matching_date = ride.departure_datetime.date() + timedelta(days=1)

        # ---------- act ----------
        items = ride_storage.search_rides(
            from_location="Chennai",
            to_location="Bengaluru",
            ride_date=non_matching_date,  # different date it should not match
            vehicle_category=None,
            preferences=[],
        )

        # ---------- assert ----------
        assert items == []