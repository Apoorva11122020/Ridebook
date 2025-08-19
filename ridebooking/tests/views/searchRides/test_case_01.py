
import pytest
from uuid import  UUID
from datetime import datetime, timedelta

from dsu.test_cases.utils.test_utils import TestUtils
from . import APP_NAME, OPERATION_NAME, REQUEST_METHOD, URL_SUFFIX, URL_BASE_PATH

from ridebooking.tests.factories.models import UserFactory, VehicleFactory, RideFactory, UserVehicleFactory,ReviewFactory



class TestCase01SearchRidesAPITestCase(TestUtils):
    APP_NAME = APP_NAME
    URL_BASE_PATH = URL_BASE_PATH
    OPERATION_NAME = OPERATION_NAME
    REQUEST_METHOD = REQUEST_METHOD
    URL_SUFFIX = URL_SUFFIX
    SECURITY = {'oauth': {'scopes': ['read']}}

    @pytest.mark.django_db
    def test_case(self, snapshot):
        # -------- arrange --------
        fixed_dt = datetime(2099, 12, 31, 10, 0, 0)

        rider = UserFactory(
            user_id=UUID("5e8e5e6a-6f2b-4a1a-93bb-1f6d7d3c8f11"),
            name="Alice",
            email="hhh@example.com",
            password="78787",
        )
        vehicle = VehicleFactory(vehicle_id=2,name="benz",category="car", car_type="sedan")

        ride = RideFactory(
            ride_id=5678,
            rider_user=rider,
            vehicle=vehicle,
            from_location="string",
            to_location="string",
            departure_datetime=fixed_dt,
            expected_arrival_time=fixed_dt + timedelta(hours=3),
            price_per_seat="350.00",
            available_seat=3,
            special_instructions="AC preferred",
        )

        UserVehicleFactory(
            owner_user=rider,
            vehicle=vehicle,
            vehicle_number="KA01AB1234",
        )

        body        = {
            "from_location": "string",
            "to_location": "string",
            "date": "2099-12-31",
            "vehicle_category": "car",
            "preferences": ["string"],
        }
        path_params  = {}
        query_params = {}
        headers      = {}

        # -------- act --------
        response = self.make_api_call(
            body=body,
            path_params=path_params,
            query_params=query_params,
            headers=headers,
            snapshot=snapshot
        )



